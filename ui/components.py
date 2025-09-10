"""
Project Koi - 공통 UI 컴포넌트 모듈
"""

import streamlit as st

def create_sidebar_menu():
    """사이드바 메뉴 생성"""
    with st.sidebar:
        st.markdown("### 🎯 메뉴")
        st.markdown("**기능을 선택하세요**")
        
        # 모든 기능을 버튼으로 세로 정리
        if st.button("🔍 고객 검색", use_container_width=True):
            st.session_state.selected_menu = "고객 검색"
        
        if st.button("➕ 새 고객 등록", use_container_width=True):
            st.session_state.selected_menu = "새 고객 등록"
        
        if st.button("💰 칩 거래", use_container_width=True):
            st.session_state.selected_menu = "칩 거래"
        
        if st.button("📊 오늘 현황", use_container_width=True):
            st.session_state.selected_menu = "오늘 현황"
        
        if st.button("📤 엑셀 내보내기", use_container_width=True):
            st.session_state.selected_menu = "엑셀 내보내기"
        
        # 기본 메뉴 설정
        if 'selected_menu' not in st.session_state:
            st.session_state.selected_menu = "고객 검색"
    
    return st.session_state.selected_menu
