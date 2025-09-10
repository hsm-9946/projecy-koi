"""
Project Koi - 현장용 메이드카페 칩 관리 시스템
리팩토링된 메인 애플리케이션
"""

import streamlit as st
from config import APP_CONFIG
from database import ProjectKoiDB
from ui import (
    apply_project_koi_theme,
    create_project_koi_header,
    show_customer_search,
    show_new_customer_registration,
    show_chip_transaction,
    show_today_status,
    show_excel_export
)
from ui.components import create_sidebar_menu
from utils.helpers import setup_logging

def main():
    """메인 애플리케이션"""
    # 로깅 설정
    logger = setup_logging()
    
    # 페이지 설정
    st.set_page_config(
        page_title=APP_CONFIG["title"],
        page_icon=APP_CONFIG["icon"],
        layout=APP_CONFIG["layout"],
        initial_sidebar_state=APP_CONFIG["sidebar_state"]
    )
    
    # 테마 적용
    apply_project_koi_theme()
    
    # 헤더 표시
    create_project_koi_header()
    
    # 데이터베이스 초기화
    db = ProjectKoiDB()
    
    # 사이드바 메뉴
    selected_menu = create_sidebar_menu()
    
    # 선택된 메뉴에 따라 화면 표시
    if selected_menu == "고객 검색":
        show_customer_search(db)
    elif selected_menu == "새 고객 등록":
        show_new_customer_registration(db)
    elif selected_menu == "칩 거래":
        show_chip_transaction(db)
    elif selected_menu == "오늘 현황":
        show_today_status(db)
    elif selected_menu == "엑셀 내보내기":
        show_excel_export(db)

if __name__ == "__main__":
    main()
