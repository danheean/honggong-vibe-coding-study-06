#!/bin/bash
# FastAPI 개발 서버 실행 스크립트

echo "================================"
echo "AI PDF 요약 서비스 Backend"
echo "================================"
echo ""

# 가상환경 확인
if [ ! -d "venv" ]; then
    echo "가상환경이 없습니다. 가상환경을 생성합니다..."
    python3 -m venv venv
    echo "✓ 가상환경 생성 완료"
    echo ""
fi

# 가상환경 활성화
echo "가상환경 활성화 중..."
source venv/bin/activate

# 의존성 설치 확인
if [ ! -f "venv/bin/uvicorn" ]; then
    echo "의존성을 설치합니다..."
    pip install -r requirements.txt
    echo "✓ 의존성 설치 완료"
    echo ""
fi

# .env 파일 확인
if [ ! -f "../.env" ]; then
    echo "⚠️  경고: 루트 디렉토리에 .env 파일이 없습니다."
    echo "   .env.example을 참고하여 .env 파일을 생성해주세요."
    echo ""
fi

# 서버 실행
echo "FastAPI 서버를 시작합니다..."
echo "서버 주소: http://localhost:8000"
echo "API 문서: http://localhost:8000/docs"
echo ""
echo "종료하려면 Ctrl+C를 누르세요."
echo "================================"
echo ""

uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
