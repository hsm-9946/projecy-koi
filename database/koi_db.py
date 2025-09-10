"""
Project Koi - 데이터베이스 클래스
현장용 메이드카페 칩 관리 시스템 데이터베이스
"""

import sqlite3
import pandas as pd
from datetime import datetime
import os
from typing import Optional, List, Dict, Any
import logging

logger = logging.getLogger(__name__)

class ProjectKoiDB:
    """Project Koi 현장용 데이터베이스"""
    
    def __init__(self, db_path: str = "koi_data.db"):
        self.db_path = db_path
        self.init_database()
    
    def get_connection(self):
        """데이터베이스 연결"""
        return sqlite3.connect(self.db_path)
    
    def init_database(self):
        """데이터베이스 초기화"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            # 고객 테이블
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS customers (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    phone TEXT UNIQUE NOT NULL,
                    balance INTEGER DEFAULT 0,
                    created_at TEXT DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            # 기존 고객 테이블에 balance 컬럼 추가 (이미 존재하는 경우)
            try:
                cursor.execute('ALTER TABLE customers ADD COLUMN balance INTEGER DEFAULT 0')
            except sqlite3.OperationalError:
                # 컬럼이 이미 존재하는 경우 무시
                pass
            
            # 거래 기록 테이블 (핵심!)
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS transactions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    customer_id INTEGER,
                    transaction_date TEXT,
                    transaction_type TEXT, -- 'add' or 'subtract'
                    amount INTEGER,
                    game_type TEXT, -- '홀덤', '바카라', '블랙잭'
                    memo TEXT,
                    created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (customer_id) REFERENCES customers (id)
                )
            ''')
            
            conn.commit()
            conn.close()
            logger.info("Project Koi 데이터베이스 초기화 완료")
            
        except Exception as e:
            logger.error(f"데이터베이스 초기화 실패: {e}")
    
    def add_customer(self, name: str, phone: str) -> bool:
        """새 고객 추가"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            # 전화번호 정리 (하이픈 제거)
            clean_phone = phone.replace('-', '').replace(' ', '')
            
            cursor.execute('''
                INSERT INTO customers (name, phone)
                VALUES (?, ?)
            ''', (name, clean_phone))
            
            conn.commit()
            conn.close()
            logger.info(f"고객 추가 완료: {name}")
            return True
            
        except sqlite3.IntegrityError:
            logger.warning(f"이미 존재하는 전화번호: {phone}")
            return False
        except Exception as e:
            logger.error(f"고객 추가 실패: {e}")
            return False
    
    def search_customers(self, query: str) -> List[Dict[str, Any]]:
        """고객 검색 (이름 또는 전화번호)"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            # 전화번호 정리
            clean_query = query.replace('-', '').replace(' ', '')
            
            cursor.execute('''
                SELECT c.*, 
                       COALESCE(SUM(CASE WHEN t.transaction_type = 'add' THEN t.amount ELSE 0 END), 0) - 
                       COALESCE(SUM(CASE WHEN t.transaction_type = 'subtract' THEN t.amount ELSE 0 END), 0) as balance
                FROM customers c
                LEFT JOIN transactions t ON c.id = t.customer_id
                WHERE c.name LIKE ? OR c.phone LIKE ? OR c.phone LIKE ?
                GROUP BY c.id
                ORDER BY c.name ASC
            ''', (f'%{query}%', f'%{query}%', f'%{clean_query}%'))
            
            customers = []
            for row in cursor.fetchall():
                customers.append({
                    'id': row[0],
                    'name': row[1],
                    'phone': row[2],
                    'created_at': row[3],
                    'balance': row[4]
                })
            
            conn.close()
            return customers
            
        except Exception as e:
            logger.error(f"고객 검색 실패: {e}")
            return []
    
    def add_transaction(self, customer_id: int, transaction_type: str, amount: int, game_type: str = "", memo: str = "") -> bool:
        """거래 기록 추가"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO transactions (customer_id, transaction_date, transaction_type, amount, game_type, memo)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (customer_id, datetime.now().strftime('%Y-%m-%d %H:%M:%S'), transaction_type, amount, game_type, memo))
            
            conn.commit()
            conn.close()
            logger.info(f"거래 기록 추가 완료: 고객 ID {customer_id}, {transaction_type} {amount}칩")
            return True
            
        except Exception as e:
            logger.error(f"거래 기록 추가 실패: {e}")
            return False
    
    def get_customer_balance(self, customer_id: int) -> int:
        """고객 현재 잔액 계산"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT COALESCE(SUM(CASE WHEN transaction_type = 'add' THEN amount ELSE 0 END), 0) - 
                       COALESCE(SUM(CASE WHEN transaction_type = 'subtract' THEN amount ELSE 0 END), 0) as balance
                FROM transactions 
                WHERE customer_id = ?
            ''', (customer_id,))
            
            result = cursor.fetchone()
            conn.close()
            return result[0] if result else 0
            
        except Exception as e:
            logger.error(f"잔액 계산 실패: {e}")
            return 0
    
    def get_today_transactions(self) -> List[Dict[str, Any]]:
        """오늘 거래 기록 조회"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            today = datetime.now().strftime('%Y-%m-%d')
            cursor.execute('''
                SELECT t.*, c.name, c.phone
                FROM transactions t
                JOIN customers c ON t.customer_id = c.id
                WHERE DATE(t.transaction_date) = ?
                ORDER BY t.created_at DESC
            ''', (today,))
            
            transactions = []
            for row in cursor.fetchall():
                transactions.append({
                    'id': row[0],
                    'customer_id': row[1],
                    'transaction_date': row[2],
                    'transaction_type': row[3],
                    'amount': row[4],
                    'game_type': row[5],
                    'memo': row[6],
                    'created_at': row[7],
                    'customer_name': row[8],
                    'customer_phone': row[9]
                })
            
            conn.close()
            return transactions
            
        except Exception as e:
            logger.error(f"오늘 거래 기록 조회 실패: {e}")
            return []
    
    def export_today_to_excel(self) -> str:
        """오늘 거래를 엑셀로 내보내기 (개별 고객 총계 포함)"""
        try:
            transactions = self.get_today_transactions()
            
            if not transactions:
                return None
            
            # 고객별 거래 집계
            customer_totals = {}
            for t in transactions:
                customer_key = f"{t['customer_name']}_{t['customer_phone']}"
                if customer_key not in customer_totals:
                    customer_totals[customer_key] = {
                        'customer_name': t['customer_name'],
                        'customer_phone': t['customer_phone'],
                        'add_chips': 0,
                        'subtract_chips': 0
                    }
                
                if t['transaction_type'] == 'add':
                    customer_totals[customer_key]['add_chips'] += t['amount']
                else:
                    customer_totals[customer_key]['subtract_chips'] += t['amount']
            
            # 엑셀 데이터 준비 (개별 고객 총계 포함)
            excel_data = []
            for customer_data in customer_totals.values():
                # 개별 고객의 총계 계산 (추가칩 - 차감칩)
                individual_total = customer_data['add_chips'] - customer_data['subtract_chips']
                excel_data.append({
                    '고객명': customer_data['customer_name'],
                    '휴대폰 번호': customer_data['customer_phone'],
                    '추가 칩': customer_data['add_chips'],
                    '차감 칩': customer_data['subtract_chips'],
                    '총계': individual_total
                })
            
            # 전체 총계 정보 추가
            total_add = sum(data['add_chips'] for data in customer_totals.values())
            total_subtract = sum(data['subtract_chips'] for data in customer_totals.values())
            grand_total = total_add - total_subtract
            
            excel_data.append({
                '고객명': '=== 전체 총계 ===',
                '휴대폰 번호': '',
                '추가 칩': total_add,
                '차감 칩': total_subtract,
                '총계': grand_total
            })
            
            # 엑셀 파일 생성
            df = pd.DataFrame(excel_data)
            filename = f"koi_{datetime.now().strftime('%Y%m%d')}.xlsx"
            filepath = os.path.join(os.getcwd(), filename)
            df.to_excel(filepath, index=False, engine='openpyxl')
            
            logger.info(f"엑셀 파일 생성 완료: {filename} (개별 고객 총계 포함)")
            return filepath
            
        except Exception as e:
            logger.error(f"엑셀 내보내기 실패: {e}")
            return None
    
    def get_total_chip_balance(self) -> int:
        """모든 고객의 총 칩 잔액 계산"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            # 모든 고객의 현재 잔액 합계
            cursor.execute('''
                SELECT SUM(balance) as total_balance
                FROM customers
            ''')
            
            result = cursor.fetchone()
            total_balance = result[0] if result[0] is not None else 0
            
            conn.close()
            logger.info(f"총 칩 잔액: {total_balance}")
            return total_balance
            
        except Exception as e:
            logger.error(f"총 칩 잔액 계산 실패: {e}")
            return 0
