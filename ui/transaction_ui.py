"""
Project Koi - 거래 관련 UI 모듈
"""

import streamlit as st
from .theme import create_neon_message

def show_chip_transaction(db):
    """칩 거래 화면 - 그리드 형식으로 개선"""
    st.markdown("## 💰 칩 거래")
    
    # 모든 고객 목록 가져오기
    all_customers = db.search_customers("")
    
    if all_customers:
        # 첫 번째 행: 고객 검색 및 선택
        st.markdown('<div class="transaction-grid-container">', unsafe_allow_html=True)
        st.markdown('<div class="grid-row">', unsafe_allow_html=True)
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.markdown("### 🔍 고객 검색")
            search_query = st.text_input("고객 이름으로 검색", placeholder="고객 이름을 입력하세요", key="customer_search")
            
            # 검색 결과 필터링
            if search_query:
                filtered_customers = [c for c in all_customers if search_query.lower() in c['name'].lower()]
            else:
                filtered_customers = all_customers
            
            if filtered_customers:
                st.markdown("**고객을 선택하세요:**")
                
                # 고객 선택 버튼들
                selected_customer = None
                for i, customer in enumerate(filtered_customers):
                    customer_display = f"{customer['name']} - {customer['phone']}"
                    
                    # 선택된 고객인지 확인
                    is_selected = ('selected_customer_id' in st.session_state and 
                                 st.session_state.selected_customer_id == customer['id'])
                    
                    # 선택된 고객은 다른 스타일로 표시
                    button_type = "primary" if is_selected else "secondary"
                    
                    if st.button(
                        customer_display, 
                        key=f"customer_btn_{i}",
                        use_container_width=True,
                        type=button_type
                    ):
                        selected_customer = customer
                        st.session_state.selected_customer_id = customer['id']
                        st.rerun()
                
                # 세션 상태에서 선택된 고객 확인
                if 'selected_customer_id' in st.session_state:
                    for customer in filtered_customers:
                        if customer['id'] == st.session_state.selected_customer_id:
                            selected_customer = customer
                            break
            else:
                st.warning("검색 결과가 없습니다.")
                selected_customer = None
        
        with col2:
            st.markdown("### 📊 현재 상태")
            if selected_customer:
                st.markdown(f"""
                <div class="status-card">
                    <div class="status-item">
                        <span class="status-label">고객명:</span>
                        <span class="status-value">{selected_customer['name']}</span>
                    </div>
                    <div class="status-item">
                        <span class="status-label">전화번호:</span>
                        <span class="status-value">{selected_customer['phone']}</span>
                    </div>
                    <div class="status-item">
                        <span class="status-label">현재 잔액:</span>
                        <span class="status-value highlight">{selected_customer['balance']}칩</span>
                    </div>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.info("고객을 선택해주세요.")
        
        st.markdown('</div>', unsafe_allow_html=True)
        
        # 두 번째 행: 거래 정보
        if selected_customer:
            st.markdown('<div class="grid-row">', unsafe_allow_html=True)
            st.markdown("### 💰 거래 정보")
            
            # 거래 유형 선택
            st.markdown("**거래 유형을 선택하세요:**")
            col_add, col_subtract = st.columns(2)
            
            with col_add:
                if st.button("➕ 칩 추가", key="add_chips", use_container_width=True):
                    st.session_state.transaction_type = "칩 추가"
                    st.rerun()
            
            with col_subtract:
                if st.button("➖ 칩 차감", key="subtract_chips", use_container_width=True):
                    st.session_state.transaction_type = "칩 차감"
                    st.rerun()
            
            # 선택된 거래 유형 표시
            if 'transaction_type' in st.session_state:
                st.markdown(f"""
                <div class="status-card">
                    <div class="status-item">
                        <span class="status-label">선택된 거래 유형:</span>
                        <span class="status-value highlight">{st.session_state.transaction_type}</span>
                    </div>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown("**선택된 거래 유형:** 선택해주세요")
            
            # 칩 수량 입력
            st.markdown("**칩 수량을 입력하세요:**")
            amount = st.number_input(
                "칩 수량", 
                min_value=1, 
                value=10, 
                key="chip_amount",
                help="거래할 칩의 수량을 입력하세요"
            )
            
            st.markdown('</div>', unsafe_allow_html=True)
            
            # 세 번째 행: 추가 정보 및 실행
            st.markdown('<div class="grid-row">', unsafe_allow_html=True)
            col1, col2 = st.columns([2, 1])
            
            with col1:
                memo = st.text_input("메모 (선택사항)", placeholder="특이사항이나 메모를 입력하세요", key="memo")
            
            with col2:
                st.markdown("### 🚀 거래 실행")
                
                # 거래 유형이 선택되었는지 확인
                if 'transaction_type' in st.session_state:
                    if st.button("거래 실행", use_container_width=True, key="execute_transaction"):
                        action = 'add' if st.session_state.transaction_type == '칩 추가' else 'subtract'
                        
                        # 차감 시 잔액 확인
                        if action == 'subtract':
                            if selected_customer['balance'] < amount:
                                create_neon_message(f"잔액 부족! 현재 {selected_customer['balance']}칩", "error")
                            else:
                                if db.add_transaction(selected_customer['id'], action, amount, "", memo):
                                    new_balance = selected_customer['balance'] - amount
                                    create_neon_message(f"✅ {amount}칩 차감 완료! 현재 잔액: {new_balance}칩", "success")
                                    st.rerun()
                        else:
                            if db.add_transaction(selected_customer['id'], action, amount, "", memo):
                                new_balance = selected_customer['balance'] + amount
                                create_neon_message(f"✅ {amount}칩 추가 완료! 현재 잔액: {new_balance}칩", "success")
                                st.rerun()
                else:
                    st.button("거래 실행", use_container_width=True, key="execute_transaction", disabled=True)
                    st.markdown("*거래 유형을 먼저 선택해주세요*")
            
            st.markdown('</div>', unsafe_allow_html=True)
        
        st.markdown('</div>', unsafe_allow_html=True)
    else:
        create_neon_message("등록된 고객이 없습니다. 먼저 고객을 등록해주세요.", "info")
