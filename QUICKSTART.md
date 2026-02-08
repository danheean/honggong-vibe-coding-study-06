# 빠른 시작 가이드

## 현재 구현 상태

✅ **완료:**
- Backend FastAPI 서버 구조
- PDF 파일 업로드 API (`POST /api/upload`)
- pdfplumber를 사용한 텍스트 추출
- 파일 검증 (형식, 크기)
- 에러 핸들링
- CORS 설정

⏳ **진행 예정:**
- AI 요약 서비스 (OpenRouter API 연동)
- Frontend React UI
- 통합 테스트

---

## Backend 실행하기

### 1단계: 가상환경 설정

```bash
cd backend

# 가상환경 생성
python3 -m venv venv

# 가상환경 활성화
source venv/bin/activate  # macOS/Linux
# 또는
venv\Scripts\activate     # Windows
```

### 2단계: 의존성 설치

```bash
pip install -r requirements.txt
```

### 3단계: 서버 실행

**방법 1: 실행 스크립트 사용 (권장)**
```bash
./run.sh
```

**방법 2: 직접 실행**
```bash
uvicorn app.main:app --reload --port 8000
```

서버가 http://localhost:8000 에서 실행됩니다.

---

## API 테스트하기

### 1. 헬스 체크

**브라우저에서:**
http://localhost:8000/api/health

**cURL로:**
```bash
curl http://localhost:8000/api/health
```

**응답:**
```json
{
  "status": "healthy",
  "version": "1.0.0",
  "features": {
    "pdf_upload": true,
    "text_extraction": true,
    "ai_summarization": false
  }
}
```

### 2. PDF 업로드 테스트

**cURL로:**
```bash
curl -X POST http://localhost:8000/api/upload \
  -F "file=@docs/sample/sample.pdf"
```

**응답 예시:**
```json
{
  "filename": "sample.pdf",
  "page_count": 44,
  "text_length": 22565,
  "text_preview": "무\n료\n특\n별\n판\n\n목차\nCHAPTER 01 1억 원을 버는 역제안 가이드 체험...",
  "processing_time": 2.5
}
```

### 3. API 문서 확인

브라우저에서:
- **Swagger UI:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc

---

## Python 스크립트로 테스트

### 텍스트 추출 테스트

```bash
cd backend
python test_extraction.py
```

### Python 코드로 API 호출

```python
import requests

# PDF 업로드
with open("../docs/sample/sample.pdf", "rb") as f:
    response = requests.post(
        "http://localhost:8000/api/upload",
        files={"file": ("sample.pdf", f, "application/pdf")}
    )

result = response.json()
print(f"파일명: {result['filename']}")
print(f"페이지 수: {result['page_count']}")
print(f"텍스트 길이: {result['text_length']:,}자")
print(f"처리 시간: {result['processing_time']}초")
print(f"\n미리보기:\n{result['text_preview']}")
```

---

## 에러 케이스 테스트

### 1. 잘못된 파일 형식

```bash
echo "test" > test.txt
curl -X POST http://localhost:8000/api/upload -F "file=@test.txt"
rm test.txt
```

응답: `"detail": "PDF 파일만 업로드 가능합니다."`

### 2. 파일 크기 초과

21MB 이상 파일 업로드 시:
응답: `"detail": "파일 크기는 20MB 이하여야 합니다."`

---

## 디렉토리 구조

```
backend/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI 앱 엔트리포인트
│   ├── config.py            # 환경 설정 (.env 로드)
│   ├── schemas.py           # Pydantic 데이터 모델
│   ├── routers/
│   │   ├── __init__.py
│   │   └── pdf.py           # PDF 업로드 API
│   └── services/
│       ├── __init__.py
│       └── pdf_extractor.py # PDF 텍스트 추출
├── venv/                    # 가상환경 (gitignore)
├── requirements.txt         # Python 의존성
├── run.sh                   # 서버 실행 스크립트
├── test_extraction.py       # 텍스트 추출 테스트
├── README.md                # Backend 문서
└── TESTING.md               # 테스트 가이드
```

---

## 환경 설정

### .env 파일 위치

환경 변수는 **프로젝트 루트 디렉토리**의 `.env` 파일에서 로드됩니다:
```
/Users/jurepi/Work/VibeCoding/honggong-vibe-coding/study-06/.env
```

### 현재 설정

```env
OPENROUTER_API_KEY=sk-or-v1-...
TEXT_MODEL=upstage/solar-pro-3:free
MOCK_MODE=false
MAX_FILE_SIZE_MB=20
API_TIMEOUT=15
ALLOWED_ORIGINS=http://localhost:5173,http://localhost:3000
```

---

## 주요 기능

### PDF 파일 업로드

- 최대 20MB
- PDF 형식만 허용 (.pdf)
- multipart/form-data 형식
- 파일 검증 (MIME type, 확장자)

### 텍스트 추출

- pdfplumber 사용
- 페이지별 텍스트 추출 후 결합
- 한글 지원
- 최소 100자 이상 추출 필요
- 최대 50,000자 제한 (AI API 입력 제한)

### 에러 핸들링

- 400: 잘못된 파일 형식
- 413: 파일 크기 초과
- 422: PDF 파싱 실패
- 500: 서버 오류

### 임시 파일 관리

- 업로드된 PDF는 임시 파일로 저장
- 처리 완료 후 자동 삭제
- 메모리 효율적 처리

---

## 로그 확인

서버 실행 시 콘솔에서 로그 확인:

```
2026-02-09 12:00:00 - app.main - INFO - ============================================================
2026-02-09 12:00:00 - app.main - INFO - AI PDF 요약 서비스 시작
2026-02-09 12:00:00 - app.main - INFO - TEXT_MODEL: upstage/solar-pro-3:free
2026-02-09 12:00:00 - app.main - INFO - MAX_FILE_SIZE: 20MB
2026-02-09 12:00:00 - app.main - INFO - ============================================================
INFO:     Uvicorn running on http://0.0.0.0:8000
```

PDF 업로드 시:
```
INFO - PDF 업로드 시작: sample.pdf (14,155,776 bytes)
INFO - 임시 파일 저장: /var/folders/.../tmp1234.pdf
INFO - PDF 열기 성공: 44페이지
INFO - 전체 텍스트 추출 완료: 22565자
INFO - 처리 완료: sample.pdf - 44페이지, 22565자, 2.5초
INFO - 임시 파일 삭제 완료
```

---

## 문제 해결

### "Module not found" 에러

```bash
# 가상환경 활성화 확인
which python
# -> backend/venv/bin/python 이어야 함

# 의존성 재설치
pip install -r requirements.txt
```

### 포트 이미 사용 중

```bash
# 8000 포트 사용 확인
lsof -i :8000

# 프로세스 종료
kill -9 <PID>

# 또는 다른 포트 사용
uvicorn app.main:app --reload --port 8001
```

### .env 파일 로드 안 됨

```bash
# .env 파일 위치 확인 (루트 디렉토리)
ls -la ../.env

# 설정 확인
cd backend
python -c "from app.config import settings; print(settings.text_model)"
```

---

## 다음 단계

### 현재 완료된 기능
1. ✅ FastAPI 서버 구조
2. ✅ PDF 업로드 API
3. ✅ 텍스트 추출 (pdfplumber)
4. ✅ 파일 검증 및 에러 핸들링
5. ✅ CORS 설정

### 다음 구현 예정
1. ⏳ AI 요약 서비스 (`app/services/ai_summarizer.py`)
2. ⏳ OpenRouter API 연동
3. ⏳ 요약 API 엔드포인트 업데이트
4. ⏳ Frontend React UI
5. ⏳ 통합 테스트

---

## 참고 자료

- **Backend README:** `backend/README.md`
- **테스트 가이드:** `backend/TESTING.md`
- **PRD:** `docs/PRD_PDF_Summarizer.md`
- **기술 명세:** `docs/TECHNICAL_SPEC.md`
- **FastAPI 문서:** https://fastapi.tiangolo.com/
- **pdfplumber 문서:** https://github.com/jsvine/pdfplumber

---

**작성일:** 2026-02-09
**버전:** 1.0 (Backend Phase 1)
