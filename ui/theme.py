"""
Project Koi - 테마 및 스타일 모듈 (리팩토링된 버전)
"""

import streamlit as st
import os
import base64

def apply_project_koi_theme():
    """Project Koi 현장용 테마 (충돌 없는 최적화 버전)"""
    st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&display=swap');

    /* 글로벌 스타일 - 현장용 다크 테마 */
    .main {
        background: linear-gradient(135deg, #0a0a0a 0%, #1a1a2e 50%, #16213e 100%);
        color: #ffffff;
        font-family: 'Orbitron', 'Segoe UI', sans-serif;
    }
    
    .stApp {
        background: transparent !important;
    }
    
    /* 헤더 스타일 - 로고 통합 */
    .project-koi-header {
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        padding: 40px 0;
        margin-bottom: 40px;
        border-bottom: 3px solid rgba(0, 255, 255, 0.4);
        box-shadow: 0 4px 20px rgba(0, 255, 255, 0.2);
        background: linear-gradient(135deg, rgba(0, 255, 255, 0.05) 0%, rgba(255, 0, 255, 0.05) 100%);
    }
    
    .project-koi-logo {
        height: 300px;
        margin-bottom: 30px;
        filter: none;
        animation: none;
    }
    
    .project-koi-title {
        font-family: 'Orbitron', sans-serif;
        font-size: 5rem;
        font-weight: 900;
        background: linear-gradient(45deg, #00ffff, #ff00ff, #ffff00, #00ffff);
        background-size: 300% 300%;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        text-shadow: none;
        margin: 0;
        animation: none;
    }
    
    .project-koi-subtitle {
        font-family: 'Orbitron', sans-serif;
        font-size: 1.6rem;
        color: #00ffff;
        margin-top: 20px;
        opacity: 1;
        text-shadow: none;
    }
    
    /* Project Koi 사이드바 스타일링 */
    section[data-testid="stSidebar"],
    .stSidebar,
    div[data-testid="stSidebar"] {
        background: linear-gradient(180deg, 
            rgba(0, 0, 0, 0.98) 0%, 
            rgba(10, 10, 30, 0.95) 50%, 
            rgba(0, 0, 0, 0.98) 100%) !important;
        border-right: 3px solid #00ffff !important;
        box-shadow: 
            0 0 30px rgba(0, 255, 255, 0.4),
            inset -2px 0 20px rgba(0, 255, 255, 0.1) !important;
        backdrop-filter: blur(10px) !important;
    }
    
    /* 세련된 네온 사이드바 버튼 */
    .stButton > button {
        background: linear-gradient(135deg, 
            rgba(0, 255, 255, 0.05) 0%, 
            rgba(255, 0, 255, 0.05) 50%, 
            rgba(0, 255, 255, 0.05) 100%);
        color: #00ffff;
        border: 1px solid rgba(0, 255, 255, 0.3);
        border-radius: 12px;
        padding: 18px 25px;
        font-family: 'Orbitron', sans-serif;
        font-weight: 600;
        font-size: 15px;
        transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
        box-shadow: 
            0 4px 20px rgba(0, 255, 255, 0.15),
            inset 0 1px 0 rgba(255, 255, 255, 0.1);
        width: 100%;
        height: 65px;
        margin-bottom: 12px;
        display: flex;
        align-items: center;
        justify-content: center;
        position: relative;
        overflow: hidden;
        backdrop-filter: blur(10px);
    }
    
    .stButton > button:before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, 
            transparent, 
            rgba(0, 255, 255, 0.1), 
            transparent);
        transition: left 0.6s ease;
    }
    
    .stButton > button:hover {
        background: linear-gradient(135deg, 
            rgba(0, 255, 255, 0.1) 0%, 
            rgba(255, 0, 255, 0.1) 50%, 
            rgba(0, 255, 255, 0.1) 100%);
        color: #ffffff;
        border-color: rgba(0, 255, 255, 0.6);
        box-shadow: 
            0 8px 32px rgba(0, 255, 255, 0.3),
            inset 0 1px 0 rgba(255, 255, 255, 0.2);
        transform: translateY(-3px) scale(1.02);
    }
    
    .stButton > button:hover:before {
        left: 100%;
    }
    
    .stButton > button:active {
        transform: translateY(-1px) scale(0.98);
        box-shadow: 
            0 4px 16px rgba(0, 255, 255, 0.4),
            inset 0 1px 0 rgba(255, 255, 255, 0.1);
    }
    
    /* 리팩토링된 입력 필드 스타일 - 기능 보존 */
    .stTextInput > div > div > input,
    .stNumberInput > div > div > input,
    .stSelectbox > div > div[data-baseweb="select"],
    div[data-testid="stTextInput"] > div > div > input,
    div[data-testid="stNumberInput"] > div > div > input,
    div[data-testid="stSelectbox"] > div > div[data-baseweb="select"] {
        background: linear-gradient(135deg, #000000 0%, #111111 100%) !important;
        color: #00ffff !important;
        border: 2px solid rgba(0, 255, 255, 0.6) !important;
        border-radius: 10px !important;
        padding: 15px 20px !important;
        font-family: 'Orbitron', sans-serif !important;
        font-size: 16px !important;
        font-weight: 700 !important;
        height: 60px !important;
        min-height: 60px !important;
        box-shadow: 
            0 0 15px rgba(0, 255, 255, 0.4),
            inset 0 2px 4px rgba(0, 255, 255, 0.1) !important;
        transition: all 0.3s ease !important;
        -webkit-appearance: none !important;
        -moz-appearance: none !important;
        appearance: none !important;
        display: flex !important;
        align-items: center !important;
        position: relative !important;
        overflow: visible !important;
        text-shadow: 0 0 20px rgba(0, 255, 255, 1) !important;
        -webkit-text-fill-color: #00ffff !important;
        cursor: pointer !important;
        pointer-events: auto !important;
    }
    
    /* 드롭다운 클릭 영역 보장 */
    .stSelectbox > div > div[data-baseweb="select"],
    div[data-testid="stSelectbox"] > div > div[data-baseweb="select"] {
        cursor: pointer !important;
        pointer-events: auto !important;
        user-select: none !important;
    }
    
    /* 드롭다운 내부 요소들 */
    .stSelectbox > div > div[data-baseweb="select"] > div,
    .stSelectbox > div > div[data-baseweb="select"] > div > div,
    div[data-testid="stSelectbox"] > div > div[data-baseweb="select"] > div,
    div[data-testid="stSelectbox"] > div > div[data-baseweb="select"] > div > div {
        pointer-events: none !important;
        cursor: pointer !important;
    }
    
    /* 리팩토링된 포커스 효과 - CSS 충돌 방지 */
    .stTextInput > div > div > input:focus,
    .stNumberInput > div > div > input:focus,
    .stSelectbox > div > div[data-baseweb="select"]:focus,
    .stSelectbox > div > div[data-baseweb="select"]:focus-within,
    div[data-testid="stTextInput"] > div > div > input:focus,
    div[data-testid="stNumberInput"] > div > div > input:focus,
    div[data-testid="stSelectbox"] > div > div[data-baseweb="select"]:focus,
    div[data-testid="stSelectbox"] > div > div[data-baseweb="select"]:focus-within {
        background: linear-gradient(135deg, #111111 0%, #222222 100%) !important;
        color: #ffffff !important;
        border-color: #00ffff !important;
        box-shadow: 
            0 0 25px rgba(0, 255, 255, 0.8),
            inset 0 2px 4px rgba(0, 255, 255, 0.2) !important;
        outline: none !important;
        transform: translateY(-2px) scale(1.02) !important;
        text-shadow: 0 0 25px rgba(0, 255, 255, 1) !important;
        -webkit-text-fill-color: #ffffff !important;
    }
    
    /* 강력한 네온 플레이스홀더 스타일 */
    .stTextInput > div > div > input::placeholder,
    .stNumberInput > div > div > input::placeholder,
    div[data-testid="stTextInput"] input::placeholder,
    div[data-testid="stNumberInput"] input::placeholder {
        color: rgba(0, 255, 255, 0.8) !important;
        font-weight: 600 !important;
        opacity: 0.9 !important;
        font-style: italic !important;
        text-shadow: 0 0 10px rgba(0, 255, 255, 0.6) !important;
    }
    
    /* 드롭다운 팝오버 스타일 - 흰 배경 완전 제거 및 간격 최적화 */
    div[data-baseweb="popover"] {
        z-index: 9999 !important;
        background: linear-gradient(135deg, rgba(0, 0, 0, 0.95) 0%, rgba(10, 10, 30, 0.95) 100%) !important;
        background-color: transparent !important;
        border: 2px solid rgba(0, 255, 255, 0.8) !important;
        border-radius: 8px !important;
        box-shadow: 
            0 0 40px rgba(0, 255, 255, 0.7),
            inset 0 2px 4px rgba(0, 255, 255, 0.2) !important;
        color: #00ffff !important;
        font-family: 'Orbitron', sans-serif !important;
        font-size: 14px !important;
        font-weight: 600 !important;
        backdrop-filter: blur(15px) !important;
        max-height: 200px !important;
        overflow-y: auto !important;
        padding: 2px 0 !important;
        margin: 0 !important;
    }
    
    /* 드롭다운 팝오버 내부 모든 요소 흰 배경 제거 */
    div[data-baseweb="popover"] * {
        background: transparent !important;
        background-color: transparent !important;
    }
    
    /* 드롭다운 팝오버 ul, li 요소들 - 간격 최적화 */
    div[data-baseweb="popover"] ul,
    div[data-baseweb="popover"] li,
    div[data-baseweb="popover"] div,
    div[data-baseweb="popover"] [data-baseweb="menu"],
    div[data-baseweb="popover"] [data-baseweb="menu-item"] {
        background: transparent !important;
        background-color: transparent !important;
        margin: 0 !important;
        padding: 0 !important;
        list-style: none !important;
        line-height: 1 !important;
    }
    
    /* 드롭다운 ul 요소 간격 제거 */
    div[data-baseweb="popover"] ul {
        padding: 0 !important;
        margin: 0 !important;
        border: none !important;
    }
    
    /* 드롭다운 옵션 스타일 - 극도로 좁은 간격 */
    div[data-baseweb="popover"] li,
    div[data-baseweb="popover"] div[role="option"],
    div[data-baseweb="popover"] ul li,
    div[data-baseweb="popover"] [role="option"],
    div[data-baseweb="popover"] [data-baseweb="menu-item"],
    div[data-baseweb="popover"] [data-baseweb="menu"] li {
        background: transparent !important;
        background-color: transparent !important;
        color: #00ffff !important;
        font-family: 'Orbitron', sans-serif !important;
        font-size: 14px !important;
        font-weight: 600 !important;
        padding: 2px 8px !important;
        margin: 0 !important;
        border: none !important;
        border-bottom: 1px solid rgba(0, 255, 255, 0.15) !important;
        transition: all 0.3s ease !important;
        cursor: pointer !important;
        min-height: 20px !important;
        height: 20px !important;
        max-height: 20px !important;
        line-height: 16px !important;
        display: flex !important;
        align-items: center !important;
        position: relative !important;
        overflow: hidden !important;
        text-shadow: 0 0 15px rgba(0, 255, 255, 0.8) !important;
        box-sizing: border-box !important;
    }
    
    /* 드롭다운 옵션 호버 효과 - 극도로 좁은 간격 */
    div[data-baseweb="popover"] li:hover,
    div[data-baseweb="popover"] div[role="option"]:hover,
    div[data-baseweb="popover"] ul li:hover,
    div[data-baseweb="popover"] [role="option"]:hover,
    div[data-baseweb="popover"] [data-baseweb="menu-item"]:hover,
    div[data-baseweb="popover"] [data-baseweb="menu"] li:hover {
        background: linear-gradient(135deg, rgba(0, 255, 255, 0.2) 0%, rgba(255, 0, 255, 0.2) 100%) !important;
        background-color: transparent !important;
        color: #ffffff !important;
        box-shadow: 
            0 0 18px rgba(0, 255, 255, 0.8),
            inset 0 1px 1px rgba(0, 255, 255, 0.3) !important;
        transform: translateX(1px) !important;
        border-color: #00ffff !important;
        text-shadow: 0 0 16px rgba(0, 255, 255, 1) !important;
        height: 20px !important;
        min-height: 20px !important;
        max-height: 20px !important;
    }
    
    /* 선택된 옵션 스타일 - 극도로 좁은 간격 */
    div[data-baseweb="popover"] li[aria-selected="true"],
    div[data-baseweb="popover"] div[role="option"][aria-selected="true"],
    div[data-baseweb="popover"] [data-baseweb="menu-item"][aria-selected="true"] {
        background: linear-gradient(135deg, rgba(0, 255, 255, 0.3) 0%, rgba(255, 0, 255, 0.3) 100%) !important;
        background-color: transparent !important;
        color: #ffff00 !important;
        text-shadow: 0 0 20px rgba(255, 255, 0, 1) !important;
        font-weight: 900 !important;
        box-shadow: 
            0 0 22px rgba(255, 255, 0, 0.6),
            inset 0 1px 1px rgba(255, 255, 255, 0.2) !important;
        height: 20px !important;
        min-height: 20px !important;
        max-height: 20px !important;
    }
    
    /* 세련된 네온 숫자 입력 버튼 */
    .stNumberInput button {
        background: linear-gradient(135deg, 
            rgba(0, 255, 255, 0.08) 0%, 
            rgba(255, 0, 255, 0.08) 50%, 
            rgba(0, 255, 255, 0.08) 100%) !important;
        color: #00ffff !important;
        border: 1px solid rgba(0, 255, 255, 0.4) !important;
        border-radius: 8px !important;
        width: 45px !important;
        height: 45px !important;
        margin: 0 6px !important;
        font-family: 'Orbitron', sans-serif !important;
        font-weight: 600 !important;
        font-size: 18px !important;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
        box-shadow: 
            0 2px 12px rgba(0, 255, 255, 0.2),
            inset 0 1px 0 rgba(255, 255, 255, 0.1) !important;
        display: flex !important;
        align-items: center !important;
        justify-content: center !important;
        position: relative !important;
        overflow: hidden !important;
        backdrop-filter: blur(8px) !important;
    }
    
    .stNumberInput button:before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, 
            transparent, 
            rgba(0, 255, 255, 0.15), 
            transparent);
        transition: left 0.4s ease;
    }
    
    .stNumberInput button:hover {
        background: linear-gradient(135deg, 
            rgba(0, 255, 255, 0.15) 0%, 
            rgba(255, 0, 255, 0.15) 50%, 
            rgba(0, 255, 255, 0.15) 100%) !important;
        color: #ffffff !important;
        border-color: rgba(0, 255, 255, 0.7) !important;
        box-shadow: 
            0 4px 20px rgba(0, 255, 255, 0.4),
            inset 0 1px 0 rgba(255, 255, 255, 0.2) !important;
        transform: scale(1.05) translateY(-2px) !important;
    }
    
    .stNumberInput button:hover:before {
        left: 100%;
    }
    
    .stNumberInput button:active {
        transform: scale(0.95) translateY(0px) !important;
        box-shadow: 
            0 1px 8px rgba(0, 255, 255, 0.5),
            inset 0 1px 0 rgba(255, 255, 255, 0.1) !important;
    }
    
    /* 통합 숫자 입력 레이아웃 */
    .stNumberInput > div {
        display: flex;
        align-items: center;
        gap: 15px;
        justify-content: space-between;
        padding: 5px 0;
    }
    
    .stNumberInput > div > div {
        flex: 1;
        display: flex;
        align-items: center;
        justify-content: center;
    }
    
    /* 강력한 네온 드롭다운 화살표 아이콘 */
    .stSelectbox svg,
    div[data-testid="stSelectbox"] svg {
        color: #00ffff !important;
        filter: drop-shadow(0 0 15px rgba(0, 255, 255, 1)) !important;
        width: 24px !important;
        height: 24px !important;
        transition: all 0.3s ease !important;
        animation: neonPulse 2s infinite !important;
    }
    
    @keyframes neonPulse {
        0%, 100% { 
            filter: drop-shadow(0 0 15px rgba(0, 255, 255, 1));
            transform: scale(1);
        }
        50% { 
            filter: drop-shadow(0 0 25px rgba(0, 255, 255, 1));
            transform: scale(1.1);
        }
    }
    
    .stSelectbox:hover svg,
    div[data-testid="stSelectbox"]:hover svg {
        filter: drop-shadow(0 0 30px rgba(0, 255, 255, 1)) !important;
        transform: scale(1.3) !important;
        animation: none !important;
    }
    
    /* 통합 폼 레이아웃 */
    .stForm .stSelectbox,
    .stForm .stNumberInput,
    .stForm .stTextInput {
        margin-bottom: 20px;
    }
    
    .stForm .stColumns {
        gap: 20px;
    }
    
    .stForm label {
        color: rgba(0, 255, 255, 0.9) !important;
        font-family: 'Orbitron', sans-serif !important;
        font-weight: 700 !important;
        font-size: 16px !important;
        text-shadow: 0 0 10px rgba(0, 255, 255, 0.6) !important;
        margin-bottom: 12px;
        display: block;
    }
    
    /* 통합 섹션 제목 스타일 */
    h2, h3 {
        color: #00ffff !important;
        font-family: 'Orbitron', sans-serif !important;
        font-weight: 700 !important;
        font-size: 1.5rem !important;
        text-shadow: 0 0 15px rgba(0, 255, 255, 0.7) !important;
        margin-bottom: 25px !important;
        margin-top: 10px !important;
        letter-spacing: 1px !important;
    }
    
    h3 {
        font-size: 1.3rem !important;
        margin-bottom: 20px !important;
    }
    
    /* 통합 고객 정보 카드 */
    .customer-card {
        background: linear-gradient(135deg, rgba(0, 255, 255, 0.1) 0%, rgba(255, 0, 255, 0.1) 100%);
        border: 2px solid rgba(0, 255, 255, 0.6);
        border-radius: 12px;
        padding: 25px;
        margin: 20px 0;
        box-shadow: 
            0 0 25px rgba(0, 255, 255, 0.4),
            inset 0 2px 4px rgba(0, 255, 255, 0.1);
    }
    
    .customer-info-text {
        color: #00ffff !important;
        font-family: 'Orbitron', sans-serif !important;
        font-weight: 700 !important;
        font-size: 18px !important;
        margin: 0 !important;
        text-shadow: 0 0 12px rgba(0, 255, 255, 0.7) !important;
        letter-spacing: 0.5px !important;
    }
    
    /* 통합 거래 섹션 그룹핑 */
    .transaction-section {
        background: linear-gradient(135deg, rgba(0, 255, 255, 0.08) 0%, rgba(255, 0, 255, 0.08) 100%);
        border: 2px solid rgba(0, 255, 255, 0.4);
        border-radius: 12px;
        padding: 25px;
        margin: 20px 0;
        box-shadow: 
            0 0 20px rgba(0, 255, 255, 0.2),
            inset 0 2px 4px rgba(0, 255, 255, 0.05);
    }
    
    .optional-section {
        background: linear-gradient(135deg, rgba(255, 0, 255, 0.08) 0%, rgba(0, 255, 255, 0.08) 100%);
        border: 2px solid rgba(255, 0, 255, 0.4);
        border-radius: 12px;
        padding: 25px;
        margin: 20px 0;
        box-shadow: 
            0 0 20px rgba(255, 0, 255, 0.2),
            inset 0 2px 4px rgba(255, 0, 255, 0.05);
    }
    
    /* 세련된 네온 거래 실행 버튼 */
    .stForm .stButton > button,
    .stButton > button[type="submit"],
    .stButton > button {
        background: linear-gradient(135deg, 
            rgba(0, 255, 255, 0.1) 0%, 
            rgba(255, 0, 255, 0.1) 50%, 
            rgba(0, 255, 255, 0.1) 100%) !important;
        color: #00ffff !important;
        border: 1px solid rgba(0, 255, 255, 0.5) !important;
        border-radius: 16px !important;
        padding: 20px 40px !important;
        font-family: 'Orbitron', sans-serif !important;
        font-weight: 600 !important;
        font-size: 16px !important;
        text-shadow: 0 0 10px rgba(0, 255, 255, 0.8) !important;
        letter-spacing: 0.5px !important;
        transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1) !important;
        box-shadow: 
            0 8px 32px rgba(0, 255, 255, 0.2),
            inset 0 1px 0 rgba(255, 255, 255, 0.1) !important;
        position: relative !important;
        overflow: hidden !important;
        height: 65px !important;
        min-height: 65px !important;
        display: flex !important;
        align-items: center !important;
        justify-content: center !important;
        backdrop-filter: blur(12px) !important;
    }
    
    .stForm .stButton > button:before,
    .stButton > button[type="submit"]:before,
    .stButton > button:before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, 
            transparent, 
            rgba(0, 255, 255, 0.2), 
            transparent);
        transition: left 0.6s ease;
    }
    
    .stForm .stButton > button:hover,
    .stButton > button[type="submit"]:hover,
    .stButton > button:hover {
        background: linear-gradient(135deg, 
            rgba(0, 255, 255, 0.2) 0%, 
            rgba(255, 0, 255, 0.2) 50%, 
            rgba(0, 255, 255, 0.2) 100%) !important;
        color: #ffffff !important;
        border-color: rgba(0, 255, 255, 0.8) !important;
        box-shadow: 
            0 12px 48px rgba(0, 255, 255, 0.4),
            inset 0 1px 0 rgba(255, 255, 255, 0.2) !important;
        transform: translateY(-4px) scale(1.03) !important;
        text-shadow: 0 0 15px rgba(0, 255, 255, 1) !important;
    }
    
    .stForm .stButton > button:hover:before,
    .stButton > button[type="submit"]:hover:before,
    .stButton > button:hover:before {
        left: 100%;
    }
    
    .stForm .stButton > button:active,
    .stButton > button[type="submit"]:active,
    .stButton > button:active {
        transform: translateY(-2px) scale(1.01) !important;
        box-shadow: 
            0 6px 24px rgba(0, 255, 255, 0.5),
            inset 0 1px 0 rgba(255, 255, 255, 0.1) !important;
    }
    
    /* 스크롤바 스타일 */
    div[data-baseweb="popover"] *::-webkit-scrollbar {
        width: 10px;
        height: 10px;
    }
    
    div[data-baseweb="popover"] *::-webkit-scrollbar-track {
        background: #000;
    }
    
    div[data-baseweb="popover"] *::-webkit-scrollbar-thumb {
        background: #00ffff;
        border-radius: 6px;
        box-shadow: 0 0 6px rgba(0,255,255,0.6);
    }
    
    div[data-baseweb="popover"] * {
        scrollbar-color: #00ffff #000;
        scrollbar-width: thin;
    }
    
    /* 반응형 디자인 */
    @media (max-width: 768px) {
        .project-koi-title {
            font-size: 3rem;
        }
        
        .project-koi-logo {
            height: 200px;
        }
        
        .stButton > button {
            height: 60px;
            font-size: 14px;
        }
    }
    
    /* Streamlit 기본 요소 숨기기 - 기능 보존 */
    .stSelectbox [data-baseweb="select"] input {
        opacity: 0 !important;
        position: absolute !important;
        pointer-events: none !important;
    }
    
    /* iOS 자동완성 배경 제거 */
    input:-webkit-autofill,
    input:-webkit-autofill:hover,
    input:-webkit-autofill:focus,
    input:-webkit-autofill:active {
        -webkit-box-shadow: 0 0 0 30px #000000 inset !important;
        -webkit-text-fill-color: #00ffff !important;
    }
    
    /* 그리드 레이아웃 스타일 */
    .transaction-grid-container {
        display: flex;
        flex-direction: column;
        gap: 25px;
        padding: 0;
        margin: 0;
        background: transparent;
        border: none;
        box-shadow: none;
    }
    
    .grid-row {
        display: flex;
        flex-direction: column;
        gap: 15px;
        padding: 20px;
        background: rgba(0, 255, 255, 0.03);
        border-radius: 8px;
        border: 1px solid rgba(0, 255, 255, 0.1);
        box-shadow: 0 0 10px rgba(0, 255, 255, 0.05);
    }
    
    /* 상태 카드 스타일 */
    .status-card {
        background: linear-gradient(135deg, rgba(0, 255, 255, 0.1) 0%, rgba(255, 0, 255, 0.1) 100%);
        border: 2px solid rgba(0, 255, 255, 0.4);
        border-radius: 12px;
        padding: 20px;
        box-shadow: 0 0 20px rgba(0, 255, 255, 0.3);
        margin: 10px 0;
    }
    
    .status-item {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 8px 0;
        border-bottom: 1px solid rgba(0, 255, 255, 0.2);
    }
    
    .status-item:last-child {
        border-bottom: none;
    }
    
    .status-label {
        color: rgba(0, 255, 255, 0.8);
        font-family: 'Orbitron', sans-serif;
        font-weight: 600;
        font-size: 14px;
    }
    
    .status-value {
        color: #00ffff;
        font-family: 'Orbitron', sans-serif;
        font-weight: 700;
        font-size: 16px;
        text-shadow: 0 0 8px rgba(0, 255, 255, 0.5);
    }
    
    .status-value.highlight {
        color: #ffff00;
        text-shadow: 0 0 12px rgba(255, 255, 0, 0.8);
        font-size: 18px;
        font-weight: 900;
    }
    
    /* 드롭다운 선택된 값 강화 - 강력한 네온 효과 */
    .stSelectbox > div > div[data-baseweb="select"] > div,
    .stSelectbox > div > div[data-baseweb="select"] > div > div,
    .stSelectbox > div > div[data-baseweb="select"] > div > div > div,
    .stSelectbox > div > div[data-baseweb="select"] span,
    .stSelectbox > div > div[data-baseweb="select"] div[data-baseweb="select"],
    div[data-testid="stSelectbox"] > div > div[data-baseweb="select"] > div,
    div[data-testid="stSelectbox"] > div > div[data-baseweb="select"] > div > div,
    .stSelectbox > div > div[data-baseweb="select"] * {
        color: #00ffff !important;
        text-shadow: 0 0 20px rgba(0, 255, 255, 1) !important;
        font-weight: 700 !important;
        font-family: 'Orbitron', sans-serif !important;
        background: transparent !important;
        background-color: transparent !important;
        pointer-events: none !important;
        -webkit-text-fill-color: #00ffff !important;
    }
    
    /* 숫자 입력 필드 값 강화 - 강력한 네온 효과 */
    .stNumberInput > div > div > input,
    .stNumberInput > div > div > input[type="number"],
    .stNumberInput input,
    .stNumberInput input[type="number"],
    div[data-testid="stNumberInput"] > div > div > input,
    div[data-testid="stNumberInput"] input,
    .stNumberInput * {
        text-shadow: 0 0 20px rgba(0, 255, 255, 1) !important;
        font-weight: 700 !important;
        color: #00ffff !important;
        background: transparent !important;
        background-color: transparent !important;
        -webkit-text-fill-color: #00ffff !important;
    }
    
    /* 통합 드롭다운 호버 효과 */
    .stSelectbox > div > div[data-baseweb="select"]:before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(0, 255, 255, 0.2), transparent);
        transition: left 0.5s ease;
    }
    
    .stSelectbox > div > div[data-baseweb="select"]:hover:before {
        left: 100%;
    }
    
    /* 드롭다운 기능 보장을 위한 추가 스타일 */
    .stSelectbox > div > div[data-baseweb="select"]:focus,
    .stSelectbox > div > div[data-baseweb="select"]:focus-within,
    div[data-testid="stSelectbox"] > div > div[data-baseweb="select"]:focus,
    div[data-testid="stSelectbox"] > div > div[data-baseweb="select"]:focus-within {
        outline: none !important;
        border-color: #00ffff !important;
        box-shadow: 
            0 0 25px rgba(0, 255, 255, 0.8),
            inset 0 2px 4px rgba(0, 255, 255, 0.2) !important;
    }
    
    /* 드롭다운 옵션 리스트 표시 보장 */
    div[data-baseweb="popover"] {
        display: block !important;
        visibility: visible !important;
        opacity: 1 !important;
        pointer-events: auto !important;
    }
    
    /* 드롭다운 옵션 클릭 가능 보장 및 흰 배경 완전 제거 */
    div[data-baseweb="popover"] li,
    div[data-baseweb="popover"] div[role="option"],
    div[data-baseweb="popover"] ul li,
    div[data-baseweb="popover"] [role="option"] {
        pointer-events: auto !important;
        cursor: pointer !important;
        background: transparent !important;
        background-color: transparent !important;
    }
    
    /* 모든 드롭다운 관련 요소 흰 배경 제거 */
    div[data-baseweb="popover"] *,
    div[data-baseweb="popover"] *:before,
    div[data-baseweb="popover"] *:after {
        background: transparent !important;
        background-color: transparent !important;
    }
    
    /* Streamlit 기본 드롭다운 스타일 덮어쓰기 */
    div[data-baseweb="popover"] [data-baseweb="menu"],
    div[data-baseweb="popover"] [data-baseweb="menu-item"] {
        background: transparent !important;
        background-color: transparent !important;
    }
    
    /* 고객 선택 버튼 스타일 */
    .stButton > button[kind="secondary"] {
        background: linear-gradient(135deg, 
            rgba(0, 255, 255, 0.08) 0%, 
            rgba(255, 0, 255, 0.08) 50%, 
            rgba(0, 255, 255, 0.08) 100%) !important;
        color: #00ffff !important;
        border: 1px solid rgba(0, 255, 255, 0.4) !important;
        border-radius: 8px !important;
        font-family: 'Orbitron', sans-serif !important;
        font-weight: 600 !important;
        font-size: 14px !important;
        padding: 8px 16px !important;
        margin: 4px 0 !important;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
        box-shadow: 
            0 2px 8px rgba(0, 255, 255, 0.2),
            inset 0 1px 0 rgba(255, 255, 255, 0.1) !important;
        text-shadow: 0 0 10px rgba(0, 255, 255, 0.8) !important;
        position: relative !important;
        overflow: hidden !important;
        backdrop-filter: blur(8px) !important;
    }
    
    .stButton > button[kind="secondary"]:hover {
        background: linear-gradient(135deg, 
            rgba(0, 255, 255, 0.15) 0%, 
            rgba(255, 0, 255, 0.15) 50%, 
            rgba(0, 255, 255, 0.15) 100%) !important;
        color: #ffffff !important;
        border-color: #00ffff !important;
        box-shadow: 
            0 4px 20px rgba(0, 255, 255, 0.4),
            inset 0 1px 0 rgba(255, 255, 255, 0.2) !important;
        text-shadow: 0 0 15px rgba(0, 255, 255, 1) !important;
        transform: translateY(-1px) !important;
    }
    
    .stButton > button[kind="secondary"]:before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, 
            transparent, 
            rgba(255, 255, 255, 0.1), 
            transparent);
        transition: left 0.5s ease;
    }
    
    .stButton > button[kind="secondary"]:hover:before {
        left: 100%;
    }
    
    /* 거래 유형 버튼 스타일 (더 강조) */
    .stButton > button[kind="secondary"]:contains("칩 추가"),
    .stButton > button[kind="secondary"]:contains("칩 차감"),
    button[kind="secondary"]:contains("칩 추가"),
    button[kind="secondary"]:contains("칩 차감") {
        background: linear-gradient(135deg, 
            rgba(0, 255, 255, 0.12) 0%, 
            rgba(255, 0, 255, 0.12) 50%, 
            rgba(0, 255, 255, 0.12) 100%) !important;
        border: 2px solid rgba(0, 255, 255, 0.6) !important;
        font-weight: 700 !important;
        font-size: 16px !important;
        padding: 12px 20px !important;
        box-shadow: 
            0 3px 12px rgba(0, 255, 255, 0.3),
            inset 0 1px 0 rgba(255, 255, 255, 0.15) !important;
        color: #00ffff !important;
        text-shadow: 0 0 10px rgba(0, 255, 255, 0.8) !important;
    }
    
    .stButton > button[kind="secondary"]:contains("칩 추가"):hover,
    .stButton > button[kind="secondary"]:contains("칩 차감"):hover,
    button[kind="secondary"]:contains("칩 추가"):hover,
    button[kind="secondary"]:contains("칩 차감"):hover {
        background: linear-gradient(135deg, 
            rgba(0, 255, 255, 0.2) 0%, 
            rgba(255, 0, 255, 0.2) 50%, 
            rgba(0, 255, 255, 0.2) 100%) !important;
        border-color: #00ffff !important;
        box-shadow: 
            0 5px 25px rgba(0, 255, 255, 0.5),
            inset 0 1px 0 rgba(255, 255, 255, 0.25) !important;
        transform: translateY(-2px) !important;
        color: #ffffff !important;
        text-shadow: 0 0 15px rgba(0, 255, 255, 1) !important;
    }
    
    /* 모든 버튼에 기본 네온 스타일 적용 */
    .stButton > button {
        background: linear-gradient(135deg, 
            rgba(0, 255, 255, 0.08) 0%, 
            rgba(255, 0, 255, 0.08) 50%, 
            rgba(0, 255, 255, 0.08) 100%) !important;
        color: #00ffff !important;
        border: 1px solid rgba(0, 255, 255, 0.4) !important;
        border-radius: 8px !important;
        font-family: 'Orbitron', sans-serif !important;
        font-weight: 600 !important;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
        box-shadow: 
            0 2px 8px rgba(0, 255, 255, 0.2),
            inset 0 1px 0 rgba(255, 255, 255, 0.1) !important;
        text-shadow: 0 0 10px rgba(0, 255, 255, 0.8) !important;
    }
    
    .stButton > button:hover {
        background: linear-gradient(135deg, 
            rgba(0, 255, 255, 0.15) 0%, 
            rgba(255, 0, 255, 0.15) 50%, 
            rgba(0, 255, 255, 0.15) 100%) !important;
        color: #ffffff !important;
        border-color: #00ffff !important;
        box-shadow: 
            0 4px 20px rgba(0, 255, 255, 0.4),
            inset 0 1px 0 rgba(255, 255, 255, 0.2) !important;
        text-shadow: 0 0 15px rgba(0, 255, 255, 1) !important;
        transform: translateY(-1px) !important;
    }
    
    /* 선택된 고객 버튼 스타일 (Primary) */
    .stButton > button[kind="primary"] {
        background: linear-gradient(135deg, 
            rgba(0, 255, 255, 0.2) 0%, 
            rgba(255, 0, 255, 0.2) 50%, 
            rgba(0, 255, 255, 0.2) 100%) !important;
        color: #ffffff !important;
        border: 2px solid #00ffff !important;
        border-radius: 8px !important;
        font-family: 'Orbitron', sans-serif !important;
        font-weight: 700 !important;
        font-size: 14px !important;
        padding: 8px 16px !important;
        margin: 4px 0 !important;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
        box-shadow: 
            0 4px 15px rgba(0, 255, 255, 0.5),
            inset 0 1px 0 rgba(255, 255, 255, 0.2) !important;
        text-shadow: 0 0 15px rgba(0, 255, 255, 1) !important;
        position: relative !important;
        overflow: hidden !important;
        backdrop-filter: blur(8px) !important;
    }
    
    .stButton > button[kind="primary"]:hover {
        background: linear-gradient(135deg, 
            rgba(0, 255, 255, 0.25) 0%, 
            rgba(255, 0, 255, 0.25) 50%, 
            rgba(0, 255, 255, 0.25) 100%) !important;
        color: #ffffff !important;
        border-color: #00ffff !important;
        box-shadow: 
            0 6px 25px rgba(0, 255, 255, 0.6),
            inset 0 1px 0 rgba(255, 255, 255, 0.3) !important;
        text-shadow: 0 0 20px rgba(0, 255, 255, 1) !important;
        transform: translateY(-2px) !important;
    }
</style>
""", unsafe_allow_html=True)

def create_project_koi_header():
    """Project Koi 헤더 생성"""
    # 로고 이미지 인코딩
    logo_path = os.path.join(os.path.dirname(__file__), "..", "images", "project_koi_logo.png")
    
    if os.path.exists(logo_path):
        with open(logo_path, "rb") as f:
            logo_data = base64.b64encode(f.read()).decode()
            logo_html = f'<img src="data:image/png;base64,{logo_data}" class="project-koi-logo" alt="Project Koi Logo">'
    else:
        logo_html = '<div class="project-koi-logo" style="background: linear-gradient(45deg, #00ffff, #ff00ff); border-radius: 50%;"></div>'
    
    st.markdown(f"""
    <div class="project-koi-header">
        {logo_html}
        <h1 class="project-koi-title">Project Koi</h1>
        <p class="project-koi-subtitle">프로젝트 :코이 칩 관리 시스템</p>
    </div>
    """, unsafe_allow_html=True)

def create_neon_message(message: str, message_type: str = "info"):
    """네온 스타일 메시지 생성"""
    colors = {
        "success": "#00ff00",
        "error": "#ff0000", 
        "warning": "#ffff00",
        "info": "#00ffff"
    }
    
    color = colors.get(message_type, "#00ffff")
    
    st.markdown(f"""
    <div style="
        background: rgba(0, 0, 0, 0.8);
        border: 2px solid {color};
        border-radius: 8px;
        padding: 15px;
        margin: 10px 0;
        color: {color};
        font-family: 'Orbitron', sans-serif;
        font-weight: 600;
        text-align: center;
        box-shadow: 0 0 20px {color}40;
        text-shadow: 0 0 10px {color};
    ">
        {message}
    </div>
    """, unsafe_allow_html=True)