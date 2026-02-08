# AI PDF 요약 서비스 (study-06)

PDF 문서를 업로드하면 AI가 자동으로 핵심 내용을 한글로 요약해주는 웹 애플리케이션입니다.

![Project Status](https://img.shields.io/badge/status-in_progress-orange)
![Python](https://img.shields.io/badge/python-3.10+-blue)
![React](https://img.shields.io/badge/react-18+-61dafb)
![FastAPI](https://img.shields.io/badge/fastapi-0.110+-009688)

## 프로젝트 개요

### 주요 기능
- PDF 파일 드래그 앤 드롭 업로드
- AI 기반 자동 텍스트 추출 및 요약
- 한글 중심 인터페이스 및 요약 결과
- 3-5개 핵심 포인트 불릿 요약
- 요약 결과 복사 및 다운로드

### 기술 스택

**Backend**
- FastAPI (Python 3.10+)
- pdfplumber (PDF 텍스트 추출)
- OpenRouter API (AI 요약)
- Pydantic (데이터 검증)

**Frontend**
- React 18 + Vite
- Tailwind CSS
- react-dropzone (파일 업로드)
- Axios (HTTP 클라이언트)

**AI Model**
- OpenRouter API
- Model: `nvidia/nemotron-nano-12b-v2-vl:free`

---

## 시작하기

### 사전 요구사항

- Python 3.10 이상
- Node.js 18 이상
- OpenRouter API 키 ([openrouter.ai](https://openrouter.ai)에서 발급)

### 설치 및 실행

#### 1. 저장소 클론

```bash
git clone <repository-url>
cd study-06
```

#### 2. 환경 변수 설정

```bash
cp .env.example .env
```

`.env` 파일을 열어 API 키를 설정하세요:
```env
OPENROUTER_API_KEY=sk-or-v1-your-api-key-here
```

#### 3. Backend 설정 및 실행

```bash
# 가상환경 생성 및 활성화 (uv 권장)
uv venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# 의존성 설치
uv pip install -r backend/requirements.txt

# 서버 실행
cd backend
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Backend API: http://localhost:8000
API Docs: http://localhost:8000/docs

#### 4. Frontend 설정 및 실행

새 터미널에서:

```bash
cd frontend

# 의존성 설치
npm install

# 개발 서버 실행
npm run dev
```

Frontend: http://localhost:5173

---

## 사용 방법

### 1. PDF 업로드
- 메인 페이지에서 PDF 파일을 드래그 앤 드롭하거나 클릭하여 업로드
- 최대 20MB, PDF 형식만 지원

### 2. 요약 생성
- 파일 업로드 후 자동으로 요약 시작
- 평균 10초 이내 요약 완료

### 3. 요약 결과 확인
- 3-5개의 핵심 포인트로 구성된 요약 확인
- 복사 버튼으로 요약 텍스트 클립보드 복사
- "새 PDF 요약하기" 버튼으로 추가 요약 가능

---

## 프로젝트 구조

```
study-06/
├── backend/              # FastAPI 백엔드
│   ├── app/
│   │   ├── main.py      # 앱 엔트리포인트
│   │   ├── routers/     # API 라우터
│   │   ├── services/    # 비즈니스 로직
│   │   ├── models/      # Pydantic 모델
│   │   └── utils/       # 유틸리티
│   ├── tests/           # 테스트 코드
│   └── requirements.txt # Python 의존성
├── frontend/            # React 프론트엔드
│   ├── src/
│   │   ├── App.jsx     # 메인 앱
│   │   ├── components/ # React 컴포넌트
│   │   └── services/   # API 호출
│   └── package.json    # Node 의존성
├── docs/               # 문서
│   ├── PRD_PDF_Summarizer.md      # 제품 요구사항 문서
│   ├── TECHNICAL_SPEC.md          # 기술 명세서
│   └── sample/                    # 샘플 파일
├── .env                # 환경 변수 (gitignore)
├── .env.example        # 환경 변수 템플릿
└── README.md           # 본 문서
```

---

## API 엔드포인트

### POST /api/summarize

PDF 파일을 업로드하고 AI 요약을 생성합니다.

**Request:**
- Content-Type: `multipart/form-data`
- Body: `file` (PDF 파일)

**Response (200 OK):**
```json
{
  "filename": "sample.pdf",
  "page_count": 10,
  "summary": "• 첫 번째 핵심 요점\n• 두 번째 핵심 요점\n• 세 번째 핵심 요점",
  "processing_time": 8.5
}
```

**Error Responses:**
- 400: 잘못된 파일 형식
- 413: 파일 크기 초과 (> 20MB)
- 422: PDF 파싱 실패
- 500: 서버 에러

### GET /api/health

서버 상태 확인

**Response (200 OK):**
```json
{
  "status": "healthy",
  "version": "1.0.0"
}
```

---

## 개발 가이드

### 테스트 실행

**Backend 테스트:**
```bash
cd backend
pytest
```

**Frontend 테스트:**
```bash
cd frontend
npm run test
```

### 코드 포맷팅

**Backend (Black):**
```bash
black backend/app
```

**Frontend (Prettier):**
```bash
cd frontend
npm run format
```

### 빌드

**Frontend 프로덕션 빌드:**
```bash
cd frontend
npm run build
```

---

## 배포

### Backend 배포 (Railway)

1. Railway 계정 생성 및 프로젝트 생성
2. 환경 변수 설정 (OPENROUTER_API_KEY 등)
3. GitHub 연동 또는 Railway CLI 사용:
   ```bash
   railway up
   ```

### Frontend 배포 (Vercel)

1. Vercel 계정 생성
2. GitHub 저장소 연결
3. 환경 변수 설정:
   ```
   VITE_API_URL=https://your-backend-url.railway.app
   ```
4. 자동 배포

---

## 환경 변수

| 변수명 | 설명 | 기본값 | 필수 |
|--------|------|--------|------|
| OPENROUTER_API_KEY | OpenRouter API 키 | - | Yes |
| TEXT_MODEL | 사용할 AI 모델 | nvidia/nemotron-nano-12b-v2-vl:free | No |
| API_TIMEOUT | API 타임아웃 (초) | 15 | No |
| MAX_FILE_SIZE_MB | 최대 파일 크기 (MB) | 20 | No |
| ALLOWED_ORIGINS | CORS 허용 오리진 | http://localhost:5173 | No |
| MOCK_MODE | Mock 모드 활성화 | false | No |

---

## 문제 해결

### PDF 텍스트 추출 실패
- 이미지 전용 PDF는 지원하지 않습니다 (OCR 미지원)
- 암호로 보호된 PDF는 지원하지 않습니다
- pdfplumber 라이브러리 버전 확인: `pip show pdfplumber`

### AI 요약 생성 실패
- OpenRouter API 키 확인: `.env` 파일의 `OPENROUTER_API_KEY`
- API 상태 확인: [OpenRouter Status](https://openrouter.ai/status)
- 네트워크 연결 확인
- 타임아웃 설정 증가: `API_TIMEOUT=30`

### CORS 에러
- Backend `.env` 파일에 Frontend URL 추가:
  ```
  ALLOWED_ORIGINS=http://localhost:5173,https://your-frontend.vercel.app
  ```

---

## 로드맵

### Version 1.0 (Current)
- [x] PRD 및 기술 명세 작성
- [x] Backend 구조 생성
- [x] PDF 업로드 및 텍스트 추출 구현
- [ ] AI 요약 서비스 구현
- [ ] Frontend UI 구현
- [ ] 통합 테스트
- [ ] 배포

### Version 1.1 (Future)
- [ ] 요약 결과 다운로드 (TXT, MD)
- [ ] 요약 길이 옵션 (간단/상세)
- [ ] 다크 모드 지원
- [ ] 영어 PDF → 한글 요약 최적화

### Version 2.0 (Future)
- [ ] 사용자 계정 및 히스토리
- [ ] 다중 PDF 업로드 및 비교
- [ ] OCR 지원 (이미지 PDF)
- [ ] 모바일 네이티브 앱

---

## 라이선스

이 프로젝트는 학습 목적으로 작성되었습니다. (honggong-vibe-coding 시리즈)

---

## 관련 프로젝트

- **study-01**: Handwritten Digit Recognition (Python/TensorFlow/CNN)
- **study-04**: FridgeChef - AI 냉장고 재료 인식 및 레시피 추천
- **study-05**: AI Empathy Diary - AI 공감 일기
- **study-06**: AI PDF 요약 서비스 (현재 프로젝트)

---

## 문의 및 기여

문의사항이나 버그 리포트는 GitHub Issues를 이용해주세요.

---

**Last Updated:** 2026-02-09
**Version:** 1.0.0
