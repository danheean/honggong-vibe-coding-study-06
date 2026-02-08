# AI PDF 요약 서비스 - Backend

FastAPI 기반의 PDF 업로드 및 텍스트 추출 백엔드 서버

## 기능

- PDF 파일 업로드 (최대 20MB)
- pdfplumber를 사용한 텍스트 추출
- OpenRouter API를 통한 AI 요약 생성 (한국어)
- 파일 검증 (형식, 크기)
- 에러 핸들링 및 재시도 로직
- CORS 설정 (프론트엔드 연동)

## 디렉토리 구조

```
backend/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI 앱 엔트리포인트
│   ├── config.py            # 환경 설정
│   ├── schemas.py           # Pydantic 모델
│   ├── routers/
│   │   ├── __init__.py
│   │   └── pdf.py           # PDF 업로드 라우터
│   └── services/
│       ├── __init__.py
│       └── pdf_extractor.py # PDF 텍스트 추출 서비스
├── requirements.txt
├── .env.example
└── README.md
```

## 설치 및 실행

### 1. 가상환경 생성 및 활성화

```bash
# Python 가상환경 생성
python3 -m venv venv

# 가상환경 활성화 (macOS/Linux)
source venv/bin/activate

# 가상환경 활성화 (Windows)
venv\Scripts\activate
```

### 2. 의존성 설치

```bash
pip install -r requirements.txt
```

### 3. 환경 변수 설정

루트 디렉토리의 `.env` 파일이 이미 존재합니다. 필요시 다음 변수를 확인하세요:

```env
OPENROUTER_API_KEY=<your_api_key>
TEXT_MODEL=upstage/solar-pro-3:free
API_TIMEOUT=15
MAX_FILE_SIZE_MB=20
ALLOWED_ORIGINS=http://localhost:5173,http://localhost:3000
```

### 4. 서버 실행

```bash
# 개발 서버 실행 (자동 reload)
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# 또는 더 간단하게
uvicorn app.main:app --reload
```

서버가 http://localhost:8000 에서 실행됩니다.

## API 문서

서버 실행 후 다음 URL에서 API 문서를 확인할 수 있습니다:

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## API 엔드포인트

### 1. PDF 업로드, 텍스트 추출 및 AI 요약

**POST /api/upload**

PDF 파일을 업로드하고 텍스트를 추출한 후 AI로 핵심 내용을 요약합니다.

**Request:**
- Content-Type: `multipart/form-data`
- Body: `file` (PDF 파일)

**Response (성공):**
```json
{
  "filename": "sample.pdf",
  "page_count": 10,
  "character_count": 5234,
  "extracted_text": "전체 추출된 텍스트...",
  "summary": "• 첫 번째 핵심 요점\n• 두 번째 핵심 요점\n• 세 번째 핵심 요점",
  "processing_time": 12.5
}
```

**Response (에러):**
```json
{
  "detail": "PDF 파일만 업로드 가능합니다."
}
```

**Status Codes:**
- 200: 성공
- 400: 잘못된 파일 형식
- 413: 파일 크기 초과
- 422: PDF 처리 오류
- 500: 서버 오류

### 2. 헬스 체크

**GET /api/health**

API 서버의 상태를 확인합니다.

**Response:**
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

## 테스트

### cURL로 테스트

```bash
# 헬스 체크
curl http://localhost:8000/api/health

# PDF 업로드 (샘플 파일 사용)
curl -X POST http://localhost:8000/api/upload \
  -F "file=@../docs/sample/sample.pdf"
```

### Python으로 테스트

```python
import requests

# PDF 업로드
with open("../docs/sample/sample.pdf", "rb") as f:
    response = requests.post(
        "http://localhost:8000/api/upload",
        files={"file": f}
    )
    print(response.json())
```

## 에러 핸들링

### 파일 크기 제한

- 최대 20MB
- 초과 시 413 에러 반환

### 파일 형식 검증

- PDF 파일만 허용 (.pdf 확장자)
- 다른 형식 시 400 에러 반환

### 텍스트 추출 실패

- 이미지 전용 PDF: "텍스트 추출이 불가능합니다"
- 손상된 PDF: "PDF 파일이 손상되었습니다"
- 텍스트 길이 부족: "텍스트가 너무 짧아 요약할 수 없습니다" (최소 100자)

## 환경 설정

### 설정 파일 위치

- 환경 변수: `/Users/jurepi/Work/VibeCoding/honggong-vibe-coding/study-06/.env`
- 설정 모듈: `app/config.py`

### 주요 설정

- `OPENROUTER_API_KEY`: OpenRouter API 키 (다음 단계에서 사용)
- `TEXT_MODEL`: 텍스트 생성 모델
- `MAX_FILE_SIZE_MB`: 최대 파일 크기
- `API_TIMEOUT`: API 타임아웃 (초)
- `ALLOWED_ORIGINS`: CORS 허용 Origin

## 구현 완료 기능

현재 구현된 기능:
- ✅ PDF 파일 업로드
- ✅ 텍스트 추출
- ✅ 파일 검증 및 에러 핸들링
- ✅ AI 요약 서비스 (`app/services/ai_summarizer.py`)
- ✅ OpenRouter API 연동 (upstage/solar-pro-3:free)
- ✅ 한국어 요약 생성 (3-5개 핵심 포인트)

## 다음 단계

프론트엔드 개발:
- ⏳ React 컴포넌트 구현
- ⏳ 파일 업로드 UI
- ⏳ 요약 결과 표시 UI
- ⏳ 프론트엔드-백엔드 연동

## 참고 자료

- FastAPI 문서: https://fastapi.tiangolo.com/
- pdfplumber 문서: https://github.com/jsvine/pdfplumber
- OpenRouter API: https://openrouter.ai/docs

## 라이선스

MIT License
