"""
Project Koi - 현황 관련 UI 모듈
"""

import streamlit as st
import pandas as pd
import os
from .theme import create_neon_message

def show_today_status(db):
    """오늘 현황 화면"""
    st.markdown("## 📊 오늘 거래 현황")
    
    today_transactions = db.get_today_transactions()
    
    if today_transactions:
        # 통계
        total_add = sum(t['amount'] for t in today_transactions if t['transaction_type'] == 'add')
        total_subtract = sum(t['amount'] for t in today_transactions if t['transaction_type'] == 'subtract')
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown(f"""
            <div class="metric-large">
                <div class="metric-value">{len(today_transactions)}</div>
                <div class="metric-label">총 거래</div>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown(f"""
            <div class="metric-large">
                <div class="metric-value">+{total_add}</div>
                <div class="metric-label">추가 칩</div>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            st.markdown(f"""
            <div class="metric-large">
                <div class="metric-value">-{total_subtract}</div>
                <div class="metric-label">차감 칩</div>
            </div>
            """, unsafe_allow_html=True)
        
        # 거래 목록
        st.markdown("### 📝 오늘 거래 목록")
        for transaction in today_transactions:
            transaction_class = "transaction-add" if transaction['transaction_type'] == 'add' else "transaction-subtract"
            st.markdown(f"""
            <div class="transaction-card {transaction_class}">
                <strong>{transaction['customer_name']}</strong> ({transaction['customer_phone']})<br>
                {transaction['transaction_type'] == 'add' and '+' or '-'}{transaction['amount']}칩 | 
                {transaction['game_type'] or '일반'} | 
                {transaction['memo'] or '메모 없음'} | 
                {transaction['transaction_date']}
            </div>
            """, unsafe_allow_html=True)
    else:
        create_neon_message("오늘 거래가 없습니다.", "info")

def show_excel_export(db):
    """엑셀 내보내기 화면"""
    st.markdown("## 📤 엑셀 내보내기")
    
    # 총 칩 잔액 표시
    total_balance = db.get_total_chip_balance()
    st.markdown(f"""
    <div class="customer-card">
        <p class="customer-info-text">💰 전체 고객 총 칩 잔액: {total_balance:,}칩</p>
    </div>
    """, unsafe_allow_html=True)
    
    today_transactions = db.get_today_transactions()
    
    if today_transactions:
        st.markdown(f"### 오늘 거래 내역 ({len(today_transactions)}건)")
        
        # 미리보기
        st.markdown("#### 📋 내보낼 데이터 미리보기")
        
        # 고객별 거래 집계
        customer_totals = {}
        for t in today_transactions:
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
        
        preview_data = []
        for customer_data in customer_totals.values():
            # 개별 고객의 총계 계산 (추가칩 - 차감칩)
            individual_total = customer_data['add_chips'] - customer_data['subtract_chips']
            preview_data.append({
                '고객명': customer_data['customer_name'],
                '휴대폰 번호': customer_data['customer_phone'],
                '추가 칩': customer_data['add_chips'],
                '차감 칩': customer_data['subtract_chips'],
                '총계': f"{individual_total:,}칩"
            })
        
        # 전체 총계 정보 추가
        total_add = sum(data['add_chips'] for data in customer_totals.values())
        total_subtract = sum(data['subtract_chips'] for data in customer_totals.values())
        grand_total = total_add - total_subtract
        
        preview_data.append({
            '고객명': '=== 전체 총계 ===',
            '휴대폰 번호': '',
            '추가 칩': f"{total_add:,}칩",
            '차감 칩': f"{total_subtract:,}칩",
            '총계': f"{grand_total:,}칩"
        })
        
        df = pd.DataFrame(preview_data)
        st.dataframe(df, use_container_width=True)
        
        # 엑셀 내보내기 버튼
        if st.button("📤 엑셀 파일 생성", use_container_width=True):
            filepath = db.export_today_to_excel()
            if filepath:
                create_neon_message(f"✅ 엑셀 파일이 생성되었습니다: {os.path.basename(filepath)}", "success")
            else:
                create_neon_message("❌ 엑셀 파일 생성에 실패했습니다.", "error")
    else:
        create_neon_message("오늘 거래가 없어서 내보낼 데이터가 없습니다.", "info")
