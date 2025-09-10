# Project Koi - 메이드카페 칩 관리 시스템

현장용 메이드카페 칩 관리 시스템입니다.

## 🚀 실행 방법

### Windows 사용자 (추천)
1. [Releases](https://github.com/your-username/your-repo/releases)에서 `ProjectKoi.exe` 다운로드
2. 더블클릭하여 실행
3. 자동으로 브라우저가 열립니다
4. http://localhost:8501 에서 앱 사용

### 개발자용 실행
```bash
pip install -r requirements.txt
streamlit run app.py
```

## 📋 주요 기능

- **고객 관리**: 고객 등록, 검색, 정보 관리
- **칩 거래**: 칩 추가/차감, 거래 기록
- **현황 조회**: 오늘 거래 현황, 통계
- **엑셀 내보내기**: 거래 내역 엑셀 파일 생성

## 🛠️ 기술 스택

- **Frontend**: Streamlit
- **Backend**: Python
- **Database**: SQLite
- **Export**: Excel (openpyxl)

## 📁 프로젝트 구조

```
├── app.py                 # 메인 애플리케이션
├── config/               # 설정 파일
├── database/             # 데이터베이스 모듈
├── ui/                   # UI 컴포넌트
├── utils/                # 유틸리티 함수
├── images/               # 이미지 리소스
└── requirements.txt      # 의존성 패키지
```

## 🔧 빌드

Windows 실행 파일은 GitHub Actions를 통해 자동으로 빌드됩니다.

## 📝 라이선스

이 프로젝트는 MIT 라이선스 하에 배포됩니다.