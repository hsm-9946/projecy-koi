"""
Project Koi - 유틸리티 함수들
"""

import logging
from config import LOGGING_CONFIG

def setup_logging():
    """로깅 설정"""
    logging.basicConfig(level=getattr(logging, LOGGING_CONFIG["level"]))
    return logging.getLogger(__name__)

def format_phone_number(phone: str) -> str:
    """전화번호 포맷팅"""
    clean_phone = phone.replace('-', '').replace(' ', '')
    if len(clean_phone) == 11:
        return f"{clean_phone[:3]}-{clean_phone[3:7]}-{clean_phone[7:]}"
    return phone

def validate_phone_number(phone: str) -> bool:
    """전화번호 유효성 검사"""
    clean_phone = phone.replace('-', '').replace(' ', '')
    return len(clean_phone) == 11 and clean_phone.isdigit()
