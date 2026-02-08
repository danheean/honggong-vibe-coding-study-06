"""
FastAPI 애플리케이션 엔트리포인트
PDF 업로드 및 텍스트 추출 기능을 제공하는 백엔드 서버
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import logging

from app.routers import pdf
from app.config import settings

# 로깅 설정
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

# FastAPI 앱 생성
app = FastAPI(
    title="AI PDF 요약 서비스",
    description="PDF 문서를 업로드하면 AI가 핵심 내용을 요약해주는 API",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# CORS 설정
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

logger.info(f"CORS 허용 Origin: {settings.origins_list}")

# 라우터 등록
app.include_router(pdf.router)


@app.get("/", tags=["root"])
async def root():
    """루트 엔드포인트"""
    return {
        "message": "AI PDF 요약 서비스 API",
        "version": "1.0.0",
        "docs": "/docs",
        "health": "/api/health"
    }


@app.on_event("startup")
async def startup_event():
    """애플리케이션 시작 시 실행"""
    logger.info("=" * 60)
    logger.info("AI PDF 요약 서비스 시작")
    logger.info(f"TEXT_MODEL: {settings.text_model}")
    logger.info(f"MAX_FILE_SIZE: {settings.max_file_size_mb}MB")
    logger.info(f"API_TIMEOUT: {settings.api_timeout}초")
    logger.info("=" * 60)


@app.on_event("shutdown")
async def shutdown_event():
    """애플리케이션 종료 시 실행"""
    logger.info("AI PDF 요약 서비스 종료")
