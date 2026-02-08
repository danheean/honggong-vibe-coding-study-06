#!/bin/bash
# Backend 설정 검증 스크립트

echo "=========================================="
echo "Backend 설정 검증"
echo "=========================================="
echo ""

# 색상 정의
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# 체크 카운터
PASS=0
FAIL=0

# 1. 가상환경 확인
echo "1. 가상환경 확인..."
if [ -d "venv" ]; then
    echo -e "${GREEN}✓ 가상환경 존재${NC}"
    ((PASS++))
else
    echo -e "${RED}✗ 가상환경 없음${NC}"
    ((FAIL++))
fi

# 2. requirements.txt 확인
echo "2. requirements.txt 확인..."
if [ -f "requirements.txt" ]; then
    echo -e "${GREEN}✓ requirements.txt 존재${NC}"
    ((PASS++))
else
    echo -e "${RED}✗ requirements.txt 없음${NC}"
    ((FAIL++))
fi

# 3. 환경 변수 파일 확인
echo "3. 환경 변수 파일 확인..."
if [ -f "../.env" ]; then
    echo -e "${GREEN}✓ .env 파일 존재 (루트 디렉토리)${NC}"
    ((PASS++))
else
    echo -e "${YELLOW}⚠ .env 파일 없음 (.env.example 참고)${NC}"
    ((FAIL++))
fi

# 4. Python 파일 구조 확인
echo "4. Python 파일 구조 확인..."
REQUIRED_FILES=(
    "app/__init__.py"
    "app/main.py"
    "app/config.py"
    "app/schemas.py"
    "app/routers/__init__.py"
    "app/routers/pdf.py"
    "app/services/__init__.py"
    "app/services/pdf_extractor.py"
)

ALL_FILES_EXIST=true
for file in "${REQUIRED_FILES[@]}"; do
    if [ -f "$file" ]; then
        echo -e "  ${GREEN}✓${NC} $file"
    else
        echo -e "  ${RED}✗${NC} $file"
        ALL_FILES_EXIST=false
    fi
done

if [ "$ALL_FILES_EXIST" = true ]; then
    ((PASS++))
else
    ((FAIL++))
fi

# 5. 샘플 PDF 파일 확인
echo "5. 샘플 PDF 파일 확인..."
if [ -f "../docs/sample/sample.pdf" ]; then
    SIZE=$(du -h "../docs/sample/sample.pdf" | cut -f1)
    echo -e "${GREEN}✓ 샘플 PDF 존재 (크기: $SIZE)${NC}"
    ((PASS++))
else
    echo -e "${RED}✗ 샘플 PDF 없음${NC}"
    ((FAIL++))
fi

# 6. Python 문법 검증 (가상환경 활성화 필요)
echo "6. Python 문법 검증..."
if [ -d "venv" ]; then
    source venv/bin/activate
    
    SYNTAX_OK=true
    for file in "${REQUIRED_FILES[@]}"; do
        if ! python -m py_compile "$file" 2>/dev/null; then
            echo -e "  ${RED}✗${NC} $file 문법 오류"
            SYNTAX_OK=false
        fi
    done
    
    if [ "$SYNTAX_OK" = true ]; then
        echo -e "${GREEN}✓ 모든 Python 파일 문법 정상${NC}"
        ((PASS++))
    else
        echo -e "${RED}✗ 일부 파일 문법 오류${NC}"
        ((FAIL++))
    fi
    
    deactivate
else
    echo -e "${YELLOW}⚠ 가상환경 없음 - 문법 검증 건너뜀${NC}"
fi

# 7. 문서 파일 확인
echo "7. 문서 파일 확인..."
DOC_FILES=(
    "README.md"
    "TESTING.md"
    ".env.example"
)

DOCS_EXIST=true
for file in "${DOC_FILES[@]}"; do
    if [ -f "$file" ]; then
        echo -e "  ${GREEN}✓${NC} $file"
    else
        echo -e "  ${RED}✗${NC} $file"
        DOCS_EXIST=false
    fi
done

if [ "$DOCS_EXIST" = true ]; then
    ((PASS++))
else
    ((FAIL++))
fi

# 결과 출력
echo ""
echo "=========================================="
echo "검증 결과"
echo "=========================================="
echo -e "통과: ${GREEN}$PASS${NC}"
echo -e "실패: ${RED}$FAIL${NC}"
echo "총합: $((PASS + FAIL))"
echo ""

if [ $FAIL -eq 0 ]; then
    echo -e "${GREEN}✓ 모든 검증 통과!${NC}"
    echo ""
    echo "다음 단계:"
    echo "1. 가상환경 활성화: source venv/bin/activate"
    echo "2. 서버 실행: ./run.sh"
    echo "3. API 테스트: curl http://localhost:8000/api/health"
    exit 0
else
    echo -e "${RED}✗ 일부 검증 실패${NC}"
    echo ""
    echo "문제 해결:"
    echo "1. 가상환경: python3 -m venv venv"
    echo "2. 의존성: pip install -r requirements.txt"
    echo "3. 환경변수: cp .env.example ../.env"
    exit 1
fi
