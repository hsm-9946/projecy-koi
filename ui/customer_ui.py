"""
Project Koi - 고객 관련 UI 모듈
"""

import streamlit as st
from .theme import create_neon_message

def show_customer_search(db):
    """고객 검색 화면"""
    st.markdown("## 🔍 고객 검색")
    
    # 검색창
    search_query = st.text_input(
        "전화번호 뒷자리 또는 이름으로 검색", 
        placeholder="예: 1234 또는 홍길동",
        key="search_input"
    )
    
    # 검색 결과
    if search_query:
        customers = db.search_customers(search_query)
        
        if customers:
            st.markdown(f"### 검색 결과 ({len(customers)}명)")
            
            for customer in customers:
                with st.container():
                    st.markdown(f"""
                        <div class="customer-card">
                            <h3>👤 {customer['name']}</h3>
                            <p>📞 {customer['phone']}</p>
                            <div class="chip-balance">💰 {customer['balance']}칩</div>
                        </div>
                    """, unsafe_allow_html=True)
        else:
            create_neon_message("검색 결과가 없습니다.", "info")
    else:
        create_neon_message("검색어를 입력해주세요.", "info")

def show_new_customer_registration(db):
    """새 고객 등록 화면"""
    st.markdown("## ➕ 새 고객 등록")
    
    with st.form("new_customer_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            new_name = st.text_input("고객 이름", placeholder="이름을 입력하세요")
        
        with col2:
            new_phone = st.text_input("휴대폰 번호", placeholder="010-1234-5678")
        
        initial_chips = st.number_input("초기 적립 칩", min_value=0, value=0)
        
        if st.form_submit_button("고객 등록", use_container_width=True):
            if new_name and new_phone:
                if db.add_customer(new_name, new_phone):
                    if initial_chips > 0:
                        # 초기 칩 적립
                        customer = db.search_customers(new_phone)
                        if customer:
                            db.add_transaction(customer[0]['id'], 'add', initial_chips, "", "초기 적립")
                    create_neon_message(f"✅ {new_name} 고객이 등록되었습니다!", "success")
                    st.rerun()
                else:
                    create_neon_message("❌ 이미 존재하는 전화번호입니다.", "error")
            else:
                create_neon_message("❌ 이름과 전화번호를 모두 입력해주세요.", "error")
