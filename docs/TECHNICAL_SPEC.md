# 기술 명세서: AI PDF 요약 서비스

**Version:** 1.0
**Last Updated:** 2026-02-09
**Project:** study-06

---

## 1. 시스템 아키텍처

### 1.1 전체 구조

```
┌──────────────────────────────────────────────────────────────┐
│                        Client (Browser)                       │
│                                                               │
│  ┌─────────────────────────────────────────────────────┐    │
│  │            React Frontend (SPA)                      │    │
│  │  - 파일 업로드 UI (react-dropzone)                   │    │
│  │  - 요약 결과 표시                                     │    │
│  │  - 에러 처리 및 로딩 상태                             │    │
│  └──────────────────────┬──────────────────────────────┘    │
│                         │                                     │
└─────────────────────────┼─────────────────────────────────────┘
                          │ HTTP/HTTPS
                          │ REST API
                          ▼
┌──────────────────────────────────────────────────────────────┐
│                     FastAPI Backend                          │
│                                                               │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  1. File Upload Handler                              │    │
│  │     - 파일 검증 (타입, 크기)                          │    │
│  │     - 임시 저장                                       │    │
│  ├─────────────────────────────────────────────────────┤    │
│  │  2. PDF Text Extractor                               │    │
│  │     - pdfplumber로 텍스트 추출                        │    │
│  │     - 전처리 (공백 정리)                              │    │
│  ├─────────────────────────────────────────────────────┤    │
│  │  3. AI Summarizer                                    │    │
│  │     - OpenRouter API 호출                            │    │
│  │     - 프롬프트 생성                                   │    │
│  │     - 응답 파싱                                       │    │
│  ├─────────────────────────────────────────────────────┤    │
│  │  4. Response Handler                                 │    │
│  │     - JSON 응답 생성                                  │    │
│  │     - 에러 처리                                       │    │
│  └─────────────────────────────────────────────────────┘    │
│                         │                                     │
└─────────────────────────┼─────────────────────────────────────┘
                          │ HTTPS
                          │ API Call
                          ▼
┌──────────────────────────────────────────────────────────────┐
│                   OpenRouter API                             │
│  Model: nvidia/nemotron-nano-12b-v2-vl:free                  │
└──────────────────────────────────────────────────────────────┘
```

### 1.2 디렉토리 구조

```
study-06/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py                 # FastAPI 앱 엔트리포인트
│   │   ├── routers/
│   │   │   ├── __init__.py
│   │   │   └── summarize.py        # 요약 API 라우터
│   │   ├── services/
│   │   │   ├── __init__.py
│   │   │   ├── pdf_extractor.py    # PDF 텍스트 추출
│   │   │   └── ai_summarizer.py    # AI 요약 서비스
│   │   ├── models/
│   │   │   ├── __init__.py
│   │   │   └── schemas.py          # Pydantic 모델
│   │   └── utils/
│   │       ├── __init__.py
│   │       ├── config.py           # 환경 변수 설정
│   │       └── errors.py           # 커스텀 에러
│   ├── tests/
│   │   ├── test_pdf_extractor.py
│   │   ├── test_ai_summarizer.py
│   │   └── test_api.py
│   ├── requirements.txt
│   └── .env
├── frontend/
│   ├── src/
│   │   ├── App.jsx                 # 메인 앱 컴포넌트
│   │   ├── main.jsx                # React 엔트리포인트
│   │   ├── components/
│   │   │   ├── FileUpload.jsx      # 파일 업로드 컴포넌트
│   │   │   ├── SummaryResult.jsx   # 요약 결과 표시
│   │   │   ├── LoadingSpinner.jsx  # 로딩 인디케이터
│   │   │   └── ErrorMessage.jsx    # 에러 메시지
│   │   ├── services/
│   │   │   └── api.js              # API 호출 함수
│   │   ├── styles/
│   │   │   └── index.css           # Tailwind CSS
│   │   └── utils/
│   │       └── constants.js        # 상수 정의
│   ├── public/
│   ├── package.json
│   ├── vite.config.js
│   └── tailwind.config.js
├── docs/
│   ├── PRD_PDF_Summarizer.md
│   ├── TECHNICAL_SPEC.md           # 본 문서
│   └── sample/
│       └── sample.pdf
├── .env.example
├── .gitignore
├── CLAUDE.md
└── README.md
```

---

## 2. Backend 구현 (FastAPI)

### 2.1 환경 설정

**requirements.txt**
```txt
fastapi==0.110.0
uvicorn[standard]==0.27.1
python-multipart==0.0.9
pdfplumber==0.11.0
requests==2.31.0
python-dotenv==1.0.1
pydantic==2.6.1
pydantic-settings==2.1.0
```

**.env**
```env
OPENROUTER_API_KEY=sk-or-v1-xxxxx
TEXT_MODEL=nvidia/nemotron-nano-12b-v2-vl:free
API_TIMEOUT=15
MAX_FILE_SIZE_MB=20
ALLOWED_ORIGINS=http://localhost:5173,http://localhost:3000
```

### 2.2 설정 파일 (config.py)

```python
# backend/app/utils/config.py
from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    openrouter_api_key: str
    text_model: str = "nvidia/nemotron-nano-12b-v2-vl:free"
    api_timeout: int = 15
    max_file_size_mb: int = 20
    allowed_origins: str = "http://localhost:5173"

    @property
    def max_file_size_bytes(self) -> int:
        return self.max_file_size_mb * 1024 * 1024

    @property
    def origins_list(self) -> List[str]:
        return [origin.strip() for origin in self.allowed_origins.split(",")]

    class Config:
        env_file = ".env"
        case_sensitive = False


settings = Settings()
```

### 2.3 Pydantic 모델 (schemas.py)

```python
# backend/app/models/schemas.py
from pydantic import BaseModel, Field
from typing import Optional


class SummarizeResponse(BaseModel):
    """요약 API 응답 모델"""
    filename: str = Field(..., description="업로드된 PDF 파일명")
    page_count: int = Field(..., description="PDF 페이지 수")
    summary: str = Field(..., description="AI가 생성한 요약 텍스트")
    processing_time: float = Field(..., description="처리 시간 (초)")


class ErrorResponse(BaseModel):
    """에러 응답 모델"""
    error: str = Field(..., description="에러 메시지")
    detail: Optional[str] = Field(None, description="에러 상세 정보")
```

### 2.4 PDF 텍스트 추출 서비스 (pdf_extractor.py)

```python
# backend/app/services/pdf_extractor.py
import pdfplumber
from typing import Tuple
import logging

logger = logging.getLogger(__name__)


class PDFExtractor:
    """PDF에서 텍스트를 추출하는 서비스"""

    MIN_TEXT_LENGTH = 100  # 최소 텍스트 길이
    MAX_TEXT_LENGTH = 50000  # 최대 텍스트 길이 (AI API 제한)

    @staticmethod
    def extract_text(pdf_path: str) -> Tuple[str, int]:
        """
        PDF 파일에서 텍스트를 추출합니다.

        Args:
            pdf_path: PDF 파일 경로

        Returns:
            (추출된 텍스트, 페이지 수)

        Raises:
            ValueError: PDF 파일을 읽을 수 없거나 텍스트가 너무 짧을 때
        """
        try:
            with pdfplumber.open(pdf_path) as pdf:
                page_count = len(pdf.pages)

                # 모든 페이지에서 텍스트 추출
                text_parts = []
                for page in pdf.pages:
                    text = page.extract_text()
                    if text:
                        text_parts.append(text)

                # 텍스트 결합 및 전처리
                full_text = "\n\n".join(text_parts)
                full_text = PDFExtractor._preprocess_text(full_text)

                # 텍스트 길이 검증
                if len(full_text) < PDFExtractor.MIN_TEXT_LENGTH:
                    raise ValueError(
                        f"문서의 텍스트가 너무 짧아 요약할 수 없습니다. "
                        f"(최소 {PDFExtractor.MIN_TEXT_LENGTH}자 필요)"
                    )

                # 텍스트 길이 제한
                if len(full_text) > PDFExtractor.MAX_TEXT_LENGTH:
                    logger.warning(
                        f"텍스트 길이가 {len(full_text)}자로 제한을 초과하여 "
                        f"{PDFExtractor.MAX_TEXT_LENGTH}자로 잘립니다."
                    )
                    full_text = full_text[:PDFExtractor.MAX_TEXT_LENGTH]

                return full_text, page_count

        except Exception as e:
            logger.error(f"PDF 텍스트 추출 실패: {str(e)}")
            raise ValueError(f"PDF 파일을 읽을 수 없습니다: {str(e)}")

    @staticmethod
    def _preprocess_text(text: str) -> str:
        """텍스트 전처리"""
        # 연속된 공백을 하나로
        import re
        text = re.sub(r'\s+', ' ', text)
        # 연속된 줄바꿈을 두 개로 (문단 구분 유지)
        text = re.sub(r'\n{3,}', '\n\n', text)
        return text.strip()
```

### 2.5 AI 요약 서비스 (ai_summarizer.py)

```python
# backend/app/services/ai_summarizer.py
import requests
from typing import Dict, Any
import logging
from app.utils.config import settings

logger = logging.getLogger(__name__)


class AISummarizer:
    """OpenRouter API를 사용하여 텍스트를 요약하는 서비스"""

    OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"

    SUMMARIZE_PROMPT_TEMPLATE = """다음은 PDF 문서에서 추출한 텍스트입니다. 이 문서의 핵심 내용을 한글로 3-5개의 요점으로 요약해주세요.

요약 규칙:
1. 각 요점은 "•" 불릿 포인트로 시작
2. 각 요점은 1-2문장으로 간결하게 작성
3. 문서의 주요 주제, 목적, 결론을 포함
4. 객관적이고 중립적인 톤 유지
5. 전문용어는 필요 시 간단히 설명

[추출된 텍스트]
{text}

요약:"""

    @staticmethod
    def summarize(text: str) -> str:
        """
        텍스트를 AI로 요약합니다.

        Args:
            text: 요약할 텍스트

        Returns:
            요약된 텍스트

        Raises:
            Exception: API 호출 실패 시
        """
        try:
            prompt = AISummarizer.SUMMARIZE_PROMPT_TEMPLATE.format(text=text)

            headers = {
                "Authorization": f"Bearer {settings.openrouter_api_key}",
                "Content-Type": "application/json",
                "HTTP-Referer": "https://study-06.local",  # 선택사항
            }

            payload = {
                "model": settings.text_model,
                "messages": [
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                "temperature": 0.3,  # 일관성 있는 요약
                "max_tokens": 800,
            }

            logger.info(f"OpenRouter API 요청: model={settings.text_model}")

            response = requests.post(
                AISummarizer.OPENROUTER_URL,
                headers=headers,
                json=payload,
                timeout=settings.api_timeout
            )

            response.raise_for_status()
            result = response.json()

            # 응답에서 요약 텍스트 추출
            summary = result["choices"][0]["message"]["content"].strip()

            logger.info(f"요약 생성 성공: {len(summary)}자")
            return summary

        except requests.exceptions.Timeout:
            logger.error("API 타임아웃")
            raise Exception("요약 생성 시간 초과. 다시 시도해주세요.")

        except requests.exceptions.RequestException as e:
            logger.error(f"API 요청 실패: {str(e)}")
            raise Exception("일시적인 오류가 발생했습니다. 잠시 후 다시 시도해주세요.")

        except (KeyError, IndexError) as e:
            logger.error(f"API 응답 파싱 실패: {str(e)}")
            raise Exception("요약 생성에 실패했습니다. 다시 시도해주세요.")
```

### 2.6 API 라우터 (summarize.py)

```python
# backend/app/routers/summarize.py
from fastapi import APIRouter, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse
import tempfile
import os
import time
import logging
from app.models.schemas import SummarizeResponse, ErrorResponse
from app.services.pdf_extractor import PDFExtractor
from app.services.ai_summarizer import AISummarizer
from app.utils.config import settings

router = APIRouter(prefix="/api", tags=["summarize"])
logger = logging.getLogger(__name__)


@router.post(
    "/summarize",
    response_model=SummarizeResponse,
    responses={
        400: {"model": ErrorResponse},
        413: {"model": ErrorResponse},
        422: {"model": ErrorResponse},
        500: {"model": ErrorResponse},
    }
)
async def summarize_pdf(file: UploadFile = File(...)):
    """
    PDF 파일을 업로드하고 AI 요약을 생성합니다.

    - **file**: PDF 파일 (최대 20MB)

    Returns:
        - filename: 파일명
        - page_count: 페이지 수
        - summary: AI 요약 텍스트
        - processing_time: 처리 시간 (초)
    """
    start_time = time.time()
    temp_file_path = None

    try:
        # 1. 파일 타입 검증
        if not file.filename.endswith('.pdf'):
            raise HTTPException(
                status_code=400,
                detail="PDF 파일만 업로드 가능합니다."
            )

        # 2. 파일 크기 검증
        file.file.seek(0, 2)  # 파일 끝으로 이동
        file_size = file.file.tell()
        file.file.seek(0)  # 파일 처음으로 되돌리기

        if file_size > settings.max_file_size_bytes:
            raise HTTPException(
                status_code=413,
                detail=f"파일 크기는 {settings.max_file_size_mb}MB 이하여야 합니다."
            )

        logger.info(f"PDF 업로드: {file.filename} ({file_size} bytes)")

        # 3. 임시 파일로 저장
        with tempfile.NamedTemporaryFile(delete=False, suffix='.pdf') as temp_file:
            temp_file_path = temp_file.name
            content = await file.read()
            temp_file.write(content)

        # 4. PDF 텍스트 추출
        try:
            text, page_count = PDFExtractor.extract_text(temp_file_path)
        except ValueError as e:
            raise HTTPException(status_code=422, detail=str(e))

        logger.info(f"텍스트 추출 완료: {len(text)}자, {page_count}페이지")

        # 5. AI 요약 생성
        try:
            summary = AISummarizer.summarize(text)
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))

        # 6. 응답 생성
        processing_time = time.time() - start_time

        return SummarizeResponse(
            filename=file.filename,
            page_count=page_count,
            summary=summary,
            processing_time=round(processing_time, 2)
        )

    except HTTPException:
        raise

    except Exception as e:
        logger.error(f"예상치 못한 에러: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail="서버 오류가 발생했습니다."
        )

    finally:
        # 7. 임시 파일 삭제
        if temp_file_path and os.path.exists(temp_file_path):
            try:
                os.remove(temp_file_path)
                logger.info("임시 파일 삭제 완료")
            except Exception as e:
                logger.error(f"임시 파일 삭제 실패: {str(e)}")
```

### 2.7 메인 앱 (main.py)

```python
# backend/app/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import logging
from app.routers import summarize
from app.utils.config import settings

# 로깅 설정
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

app = FastAPI(
    title="AI PDF 요약 서비스",
    description="PDF 문서를 업로드하면 AI가 핵심 내용을 요약해주는 API",
    version="1.0.0"
)

# CORS 설정
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 라우터 등록
app.include_router(summarize.router)


@app.get("/")
async def root():
    """루트 엔드포인트"""
    return {
        "message": "AI PDF 요약 서비스 API",
        "version": "1.0.0",
        "docs": "/docs"
    }


@app.get("/api/health")
async def health_check():
    """헬스 체크 엔드포인트"""
    return {
        "status": "healthy",
        "version": "1.0.0"
    }
```

---

## 3. Frontend 구현 (React)

### 3.1 환경 설정

**package.json**
```json
{
  "name": "pdf-summarizer-frontend",
  "version": "1.0.0",
  "type": "module",
  "scripts": {
    "dev": "vite",
    "build": "vite build",
    "preview": "vite preview"
  },
  "dependencies": {
    "react": "^18.2.0",
    "react-dom": "^18.2.0",
    "react-dropzone": "^14.2.3",
    "axios": "^1.6.7"
  },
  "devDependencies": {
    "@vitejs/plugin-react": "^4.2.1",
    "autoprefixer": "^10.4.17",
    "postcss": "^8.4.35",
    "tailwindcss": "^3.4.1",
    "vite": "^5.1.0"
  }
}
```

**vite.config.js**
```javascript
import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
  server: {
    port: 5173,
    proxy: {
      '/api': {
        target: 'http://localhost:8000',
        changeOrigin: true,
      }
    }
  }
})
```

### 3.2 API 서비스 (api.js)

```javascript
// frontend/src/services/api.js
import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

export const summarizePDF = async (file, onProgress) => {
  const formData = new FormData();
  formData.append('file', file);

  try {
    const response = await axios.post(`${API_BASE_URL}/api/summarize`, formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
      onUploadProgress: (progressEvent) => {
        if (onProgress && progressEvent.total) {
          const percentCompleted = Math.round(
            (progressEvent.loaded * 100) / progressEvent.total
          );
          onProgress(percentCompleted);
        }
      },
    });

    return {
      success: true,
      data: response.data,
    };
  } catch (error) {
    return {
      success: false,
      error: error.response?.data?.detail || '요약 생성에 실패했습니다.',
    };
  }
};

export const checkHealth = async () => {
  try {
    const response = await axios.get(`${API_BASE_URL}/api/health`);
    return response.data;
  } catch (error) {
    console.error('Health check failed:', error);
    return null;
  }
};
```

### 3.3 파일 업로드 컴포넌트 (FileUpload.jsx)

```jsx
// frontend/src/components/FileUpload.jsx
import React, { useCallback } from 'react';
import { useDropzone } from 'react-dropzone';

const FileUpload = ({ onFileSelect, isLoading }) => {
  const onDrop = useCallback((acceptedFiles) => {
    if (acceptedFiles.length > 0) {
      onFileSelect(acceptedFiles[0]);
    }
  }, [onFileSelect]);

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop,
    accept: {
      'application/pdf': ['.pdf']
    },
    maxFiles: 1,
    maxSize: 20 * 1024 * 1024, // 20MB
    disabled: isLoading,
  });

  return (
    <div
      {...getRootProps()}
      className={`
        border-2 border-dashed rounded-xl p-12 text-center cursor-pointer
        transition-all duration-200
        ${isDragActive
          ? 'border-blue-500 bg-blue-50'
          : 'border-gray-300 hover:border-blue-400 hover:bg-gray-50'
        }
        ${isLoading ? 'opacity-50 cursor-not-allowed' : ''}
      `}
    >
      <input {...getInputProps()} />

      <div className="flex flex-col items-center gap-4">
        <svg
          className="w-16 h-16 text-blue-500"
          fill="none"
          stroke="currentColor"
          viewBox="0 0 24 24"
        >
          <path
            strokeLinecap="round"
            strokeLinejoin="round"
            strokeWidth={2}
            d="M7 16a4 4 0 01-.88-7.903A5 5 0 1115.9 6L16 6a5 5 0 011 9.9M15 13l-3-3m0 0l-3 3m3-3v12"
          />
        </svg>

        {isDragActive ? (
          <p className="text-lg font-medium text-blue-600">
            파일을 여기에 놓으세요
          </p>
        ) : (
          <>
            <p className="text-lg font-medium text-gray-700">
              PDF 파일을 드래그하거나 클릭하여 업로드하세요
            </p>
            <p className="text-sm text-gray-500">
              최대 20MB까지 업로드 가능합니다
            </p>
          </>
        )}
      </div>
    </div>
  );
};

export default FileUpload;
```

### 3.4 요약 결과 컴포넌트 (SummaryResult.jsx)

```jsx
// frontend/src/components/SummaryResult.jsx
import React, { useState } from 'react';

const SummaryResult = ({ result, onReset }) => {
  const [copied, setCopied] = useState(false);

  const handleCopy = () => {
    navigator.clipboard.writeText(result.summary);
    setCopied(true);
    setTimeout(() => setCopied(false), 2000);
  };

  return (
    <div className="bg-white rounded-xl shadow-lg p-8 max-w-3xl mx-auto">
      {/* 헤더 */}
      <div className="flex items-start justify-between mb-6">
        <div>
          <h2 className="text-2xl font-bold text-gray-800 mb-2">
            요약 완료
          </h2>
          <p className="text-sm text-gray-500">
            {result.filename} • {result.page_count}페이지 • {result.processing_time}초
          </p>
        </div>

        <button
          onClick={handleCopy}
          className="flex items-center gap-2 px-4 py-2 bg-gray-100 hover:bg-gray-200 rounded-lg transition-colors"
        >
          {copied ? (
            <>
              <svg className="w-5 h-5 text-green-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5 13l4 4L19 7" />
              </svg>
              <span className="text-sm font-medium text-green-600">복사됨</span>
            </>
          ) : (
            <>
              <svg className="w-5 h-5 text-gray-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M8 5H6a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2v-1M8 5a2 2 0 002 2h2a2 2 0 002-2M8 5a2 2 0 012-2h2a2 2 0 012 2m0 0h2a2 2 0 012 2v3m2 4H10m0 0l3-3m-3 3l3 3" />
              </svg>
              <span className="text-sm font-medium text-gray-600">복사</span>
            </>
          )}
        </button>
      </div>

      {/* 요약 내용 */}
      <div className="prose max-w-none">
        <div className="bg-gray-50 rounded-lg p-6 border border-gray-200">
          <pre className="whitespace-pre-wrap font-sans text-base leading-relaxed text-gray-800">
            {result.summary}
          </pre>
        </div>
      </div>

      {/* 액션 버튼 */}
      <div className="mt-8 flex gap-4">
        <button
          onClick={onReset}
          className="flex-1 px-6 py-3 bg-blue-600 hover:bg-blue-700 text-white font-medium rounded-lg transition-colors"
        >
          새 PDF 요약하기
        </button>
      </div>
    </div>
  );
};

export default SummaryResult;
```

### 3.5 메인 앱 (App.jsx)

```jsx
// frontend/src/App.jsx
import React, { useState } from 'react';
import FileUpload from './components/FileUpload';
import SummaryResult from './components/SummaryResult';
import LoadingSpinner from './components/LoadingSpinner';
import ErrorMessage from './components/ErrorMessage';
import { summarizePDF } from './services/api';

function App() {
  const [file, setFile] = useState(null);
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);

  const handleFileSelect = async (selectedFile) => {
    setFile(selectedFile);
    setError(null);
    setLoading(true);

    const response = await summarizePDF(selectedFile);

    setLoading(false);

    if (response.success) {
      setResult(response.data);
    } else {
      setError(response.error);
    }
  };

  const handleReset = () => {
    setFile(null);
    setResult(null);
    setError(null);
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 via-white to-blue-50">
      {/* 헤더 */}
      <header className="bg-white shadow-sm">
        <div className="max-w-4xl mx-auto px-4 py-6">
          <h1 className="text-3xl font-bold text-gray-900">
            AI PDF 요약 서비스
          </h1>
          <p className="mt-2 text-gray-600">
            PDF 문서를 업로드하면 AI가 핵심 내용을 요약해드립니다
          </p>
        </div>
      </header>

      {/* 메인 컨텐츠 */}
      <main className="max-w-4xl mx-auto px-4 py-12">
        {loading ? (
          <LoadingSpinner />
        ) : result ? (
          <SummaryResult result={result} onReset={handleReset} />
        ) : (
          <>
            <FileUpload onFileSelect={handleFileSelect} isLoading={loading} />
            {error && <ErrorMessage message={error} onDismiss={() => setError(null)} />}
          </>
        )}
      </main>

      {/* 푸터 */}
      <footer className="mt-16 py-8 text-center text-sm text-gray-500">
        <p>study-06 • AI PDF 요약 서비스 v1.0</p>
      </footer>
    </div>
  );
}

export default App;
```

---

## 4. 배포 가이드

### 4.1 Backend 배포 (Railway)

1. Railway 프로젝트 생성
2. 환경 변수 설정:
   ```
   OPENROUTER_API_KEY=sk-or-v1-xxxxx
   TEXT_MODEL=nvidia/nemotron-nano-12b-v2-vl:free
   ALLOWED_ORIGINS=https://your-frontend-url.vercel.app
   ```
3. 배포 명령:
   ```bash
   railway up
   ```

### 4.2 Frontend 배포 (Vercel)

1. Vercel 프로젝트 연결
2. 환경 변수 설정:
   ```
   VITE_API_URL=https://your-backend-url.railway.app
   ```
3. 빌드 설정:
   - Build Command: `npm run build`
   - Output Directory: `dist`
4. 자동 배포

---

## 5. 테스트 시나리오

### 5.1 단위 테스트

```python
# backend/tests/test_pdf_extractor.py
import pytest
from app.services.pdf_extractor import PDFExtractor

def test_extract_text_success():
    text, pages = PDFExtractor.extract_text("tests/fixtures/sample.pdf")
    assert len(text) > 100
    assert pages > 0

def test_extract_text_invalid_pdf():
    with pytest.raises(ValueError):
        PDFExtractor.extract_text("tests/fixtures/invalid.pdf")
```

### 5.2 통합 테스트

```python
# backend/tests/test_api.py
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_summarize_api_success():
    with open("tests/fixtures/sample.pdf", "rb") as f:
        response = client.post(
            "/api/summarize",
            files={"file": ("sample.pdf", f, "application/pdf")}
        )
    assert response.status_code == 200
    assert "summary" in response.json()
```

---

## 6. 모니터링 및 로깅

### 6.1 로그 레벨
- INFO: 정상 동작 (파일 업로드, 요약 생성)
- WARNING: 비정상적이지만 처리 가능 (텍스트 길이 초과)
- ERROR: 처리 불가능한 에러 (API 실패, 파일 파싱 실패)

### 6.2 성능 메트릭
- PDF 업로드 시간
- 텍스트 추출 시간
- AI 요약 생성 시간
- 전체 처리 시간

---

## 문서 버전

| Version | Date | Changes |
|---------|------|---------|
| 1.0 | 2026-02-09 | 초안 작성 |
