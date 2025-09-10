"""
Project Koi - 메이드카페 관리 시스템 (깔끔한 버전)
불필요한 요소 제거 및 네온 스타일 최적화
"""

import streamlit as st
import sqlite3
import pandas as pd
from datetime import datetime, timedelta
import os
from typing import Optional, List, Dict, Any
import logging
from project_koi_theme import apply_project_koi_theme, create_project_koi_header, create_neon_card, create_neon_message

# 로깅 설정
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# 페이지 설정
st.set_page_config(
    page_title="Project Koi - 메이드카페 관리",
    page_icon="🐠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Project Koi 테마 적용
apply_project_koi_theme()

# Project Koi 헤더 표시
create_project_koi_header()

class ProjectKoiDB:
    """Project Koi 데이터베이스 관리 클래스"""
    
    def __init__(self, db_path: str = "maidcafe.db"):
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
                    phone_last4 TEXT,
                    total_visits INTEGER DEFAULT 0,
                    last_visit TEXT,
                    balance INTEGER DEFAULT 0,
                    total_earned INTEGER DEFAULT 0,
                    total_used INTEGER DEFAULT 0,
                    created_at TEXT DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            # 방문 기록 테이블
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS visits (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    customer_id INTEGER,
                    visit_date TEXT,
                    chips_earned INTEGER DEFAULT 0,
                    chips_used INTEGER DEFAULT 0,
                    notes TEXT,
                    FOREIGN KEY (customer_id) REFERENCES customers (id)
                )
            ''')
            
            # 칩 거래 기록 테이블
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS chip_transactions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    customer_id INTEGER,
                    transaction_type TEXT, -- 'earn', 'use', 'adjust'
                    amount INTEGER,
                    description TEXT,
                    transaction_date TEXT DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (customer_id) REFERENCES customers (id)
                )
            ''')
            
            conn.commit()
            conn.close()
            logger.info("데이터베이스 초기화 완료")
            
        except Exception as e:
            logger.error(f"데이터베이스 초기화 실패: {e}")
    
    def add_customer(self, name: str, phone: str) -> bool:
        """새 고객 추가"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            phone_last4 = phone[-4:] if len(phone) >= 4 else phone
            
            cursor.execute('''
                INSERT INTO customers (name, phone, phone_last4)
                VALUES (?, ?, ?)
            ''', (name, phone, phone_last4))
            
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
    
    def get_customer_by_phone(self, phone: str) -> Optional[Dict[str, Any]]:
        """전화번호로 고객 조회"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT * FROM customers WHERE phone = ?
            ''', (phone,))
            
            row = cursor.fetchone()
            conn.close()
            
            if row:
                return {
                    'id': row[0],
                    'name': row[1],
                    'phone': row[2],
                    'phone_last4': row[3],
                    'total_visits': row[4],
                    'last_visit': row[5],
                    'balance': row[6] or 0,
                    'total_earned': row[7] or 0,
                    'total_used': row[8] or 0
                }
            return None
            
        except Exception as e:
            logger.error(f"고객 조회 실패: {e}")
            return None
    
    def add_visit(self, customer_id: int, chips_earned: int = 0, chips_used: int = 0, notes: str = "") -> bool:
        """방문 기록 추가"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            # 방문 기록 추가
            cursor.execute('''
                INSERT INTO visits (customer_id, visit_date, chips_earned, chips_used, notes)
                VALUES (?, ?, ?, ?, ?)
            ''', (customer_id, datetime.now().strftime('%Y-%m-%d %H:%M:%S'), chips_earned, chips_used, notes))
            
            # 고객 정보 업데이트
            cursor.execute('''
                UPDATE customers 
                SET total_visits = total_visits + 1,
                    last_visit = ?,
                    balance = balance + ? - ?,
                    total_earned = total_earned + ?,
                    total_used = total_used + ?
                WHERE id = ?
            ''', (datetime.now().strftime('%Y-%m-%d %H:%M:%S'), chips_earned, chips_used, chips_earned, chips_used, customer_id))
            
            # 칩 거래 기록 추가
            if chips_earned > 0:
                cursor.execute('''
                    INSERT INTO chip_transactions (customer_id, transaction_type, amount, description)
                    VALUES (?, 'earn', ?, ?)
                ''', (customer_id, chips_earned, f"방문 적립: {notes}" if notes else "방문 적립"))
            
            if chips_used > 0:
                cursor.execute('''
                    INSERT INTO chip_transactions (customer_id, transaction_type, amount, description)
                    VALUES (?, 'use', ?, ?)
                ''', (customer_id, chips_used, f"방문 사용: {notes}" if notes else "방문 사용"))
            
            conn.commit()
            conn.close()
            logger.info(f"방문 기록 추가 완료: 고객 ID {customer_id}")
            return True
            
        except Exception as e:
            logger.error(f"방문 기록 추가 실패: {e}")
            return False
    
    def get_all_customers(self) -> List[Dict[str, Any]]:
        """모든 고객 조회"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT * FROM customers ORDER BY last_visit DESC, name ASC
            ''')
            
            customers = []
            for row in cursor.fetchall():
                customers.append({
                    'id': row[0],
                    'name': row[1],
                    'phone': row[2],
                    'phone_last4': row[3],
                    'total_visits': row[4],
                    'last_visit': row[5],
                    'balance': row[6] or 0,
                    'total_earned': row[7] or 0,
                    'total_used': row[8] or 0
                })
            
            conn.close()
            return customers
            
        except Exception as e:
            logger.error(f"고객 목록 조회 실패: {e}")
            return []
    
    def search_customers(self, query: str) -> List[Dict[str, Any]]:
        """고객 검색"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT * FROM customers 
                WHERE name LIKE ? OR phone LIKE ? OR phone_last4 LIKE ?
                ORDER BY last_visit DESC, name ASC
            ''', (f'%{query}%', f'%{query}%', f'%{query}%'))
            
            customers = []
            for row in cursor.fetchall():
                customers.append({
                    'id': row[0],
                    'name': row[1],
                    'phone': row[2],
                    'phone_last4': row[3],
                    'total_visits': row[4],
                    'last_visit': row[5],
                    'balance': row[6] or 0,
                    'total_earned': row[7] or 0,
                    'total_used': row[8] or 0
                })
            
            conn.close()
            return customers
            
        except Exception as e:
            logger.error(f"고객 검색 실패: {e}")
            return []

def main():
    """메인 애플리케이션"""
    # 데이터베이스 초기화
    db = ProjectKoiDB()
    
    # 사이드바
    with st.sidebar:
        st.markdown("### 🎯 메뉴")
        menu = st.selectbox(
            "선택하세요",
            ["🏠 대시보드", "👥 고객 관리", "📊 방문 기록", "🔍 고객 검색"]
        )
    
    # 메인 컨텐츠
    if menu == "🏠 대시보드":
        show_dashboard(db)
    elif menu == "👥 고객 관리":
        show_customer_management(db)
    elif menu == "📊 방문 기록":
        show_visit_records(db)
    elif menu == "🔍 고객 검색":
        show_customer_search(db)

def show_dashboard(db: ProjectKoiDB):
    """대시보드 표시"""
    st.markdown("## 📊 대시보드")
    
    # 통계 정보
    customers = db.get_all_customers()
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        create_neon_card("총 고객 수", f"{len(customers)}명", "metric")
    
    with col2:
        total_balance = sum(c['balance'] for c in customers)
        create_neon_card("총 잔액", f"{total_balance:,}칩", "metric")
    
    with col3:
        total_visits = sum(c['total_visits'] for c in customers)
        create_neon_card("총 방문", f"{total_visits}회", "metric")
    
    with col4:
        active_customers = len([c for c in customers if c['balance'] > 0])
        create_neon_card("활성 고객", f"{active_customers}명", "metric")
    
    # 최근 방문 고객
    st.markdown("### 🔥 최근 방문 고객")
    recent_customers = [c for c in customers if c['last_visit']][:5]
    
    if recent_customers:
        for customer in recent_customers:
            create_neon_card(
                f"👤 {customer['name']}",
                f"📞 {customer['phone']} | 💰 {customer['balance']}칩 | 🏃 {customer['total_visits']}회 방문",
                "customer"
            )
    else:
        create_neon_message("최근 방문한 고객이 없습니다.", "info")

def show_customer_management(db: ProjectKoiDB):
    """고객 관리"""
    st.markdown("## 👥 고객 관리")
    
    # 새 고객 추가
    st.markdown("### ➕ 새 고객 추가")
    
    with st.form("add_customer_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            name = st.text_input("고객 이름", placeholder="이름을 입력하세요")
        
        with col2:
            phone = st.text_input("전화번호", placeholder="010-1234-5678")
        
        submitted = st.form_submit_button("고객 추가", use_container_width=True)
        
        if submitted:
            if name and phone:
                if db.add_customer(name, phone):
                    create_neon_message(f"✅ {name} 고객이 성공적으로 추가되었습니다!", "success")
                    st.rerun()
                else:
                    create_neon_message("❌ 이미 존재하는 전화번호입니다.", "error")
            else:
                create_neon_message("❌ 이름과 전화번호를 모두 입력해주세요.", "error")
    
    # 고객 목록
    st.markdown("### 📋 고객 목록")
    customers = db.get_all_customers()
    
    if customers:
        for customer in customers:
            with st.expander(f"👤 {customer['name']} ({customer['phone']})"):
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    st.metric("현재 잔액", f"{customer['balance']}칩")
                
                with col2:
                    st.metric("총 방문", f"{customer['total_visits']}회")
                
                with col3:
                    st.metric("마지막 방문", customer['last_visit'] or "없음")
                
                # 방문 기록 추가
                st.markdown("#### 📝 방문 기록 추가")
                
                with st.form(f"visit_form_{customer['id']}"):
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        chips_earned = st.number_input("적립 칩", min_value=0, value=0, key=f"earn_{customer['id']}")
                    
                    with col2:
                        chips_used = st.number_input("사용 칩", min_value=0, value=0, key=f"use_{customer['id']}")
                    
                    notes = st.text_input("메모", placeholder="방문 메모를 입력하세요", key=f"notes_{customer['id']}")
                    
                    if st.form_submit_button("방문 기록 추가", use_container_width=True):
                        if chips_earned > 0 or chips_used > 0:
                            if db.add_visit(customer['id'], chips_earned, chips_used, notes):
                                create_neon_message("✅ 방문 기록이 추가되었습니다!", "success")
                                st.rerun()
                            else:
                                create_neon_message("❌ 방문 기록 추가에 실패했습니다.", "error")
                        else:
                            create_neon_message("❌ 적립 또는 사용 칩을 입력해주세요.", "error")
    else:
        create_neon_message("등록된 고객이 없습니다.", "info")

def show_visit_records(db: ProjectKoiDB):
    """방문 기록"""
    st.markdown("## 📊 방문 기록")
    
    # 방문 기록 조회
    try:
        conn = db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT v.*, c.name, c.phone
            FROM visits v
            JOIN customers c ON v.customer_id = c.id
            ORDER BY v.visit_date DESC
            LIMIT 50
        ''')
        
        visits = cursor.fetchall()
        conn.close()
        
        if visits:
            for visit in visits:
                create_neon_card(
                    f"👤 {visit[6]} ({visit[7]})",
                    f"📅 {visit[2]} | 💰 +{visit[3]}칩 | 💸 -{visit[4]}칩 | 📝 {visit[5] or '메모 없음'}",
                    "customer"
                )
        else:
            create_neon_message("방문 기록이 없습니다.", "info")
            
    except Exception as e:
        logger.error(f"방문 기록 조회 실패: {e}")
        create_neon_message("방문 기록을 불러올 수 없습니다.", "error")

def show_customer_search(db: ProjectKoiDB):
    """고객 검색"""
    st.markdown("## 🔍 고객 검색")
    
    search_query = st.text_input("검색어 입력", placeholder="이름, 전화번호, 또는 뒷자리 4자리")
    
    if search_query:
        customers = db.search_customers(search_query)
        
        if customers:
            st.markdown(f"### 검색 결과 ({len(customers)}명)")
            
            for customer in customers:
                create_neon_card(
                    f"👤 {customer['name']}",
                    f"📞 {customer['phone']} | 💰 {customer['balance']}칩 | 🏃 {customer['total_visits']}회 방문",
                    "customer"
                )
        else:
            create_neon_message("검색 결과가 없습니다.", "info")
    else:
        create_neon_message("검색어를 입력해주세요.", "info")

if __name__ == "__main__":
    main()
