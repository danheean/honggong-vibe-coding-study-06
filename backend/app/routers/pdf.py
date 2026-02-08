"""
PDF 업로드 및 요약 API 라우터
"""
from fastapi import APIRouter, UploadFile, File, HTTPException
import tempfile
import os
import time
import logging
from pathlib import Path

from app.schemas import SummarizeResponse, ErrorResponse
from app.services.pdf_extractor import PDFExtractor
from app.services.ai_summarizer import AISummarizer
from app.config import settings

router = APIRouter(prefix="/api", tags=["pdf"])
logger = logging.getLogger(__name__)


@router.post(
    "/upload",
    response_model=dict,
    responses={
        400: {"model": ErrorResponse, "description": "잘못된 파일 형식"},
        413: {"model": ErrorResponse, "description": "파일 크기 초과"},
        422: {"model": ErrorResponse, "description": "PDF 처리 오류"},
        500: {"model": ErrorResponse, "description": "서버 오류 또는 AI 요약 실패"},
    },
    summary="PDF 파일 업로드, 텍스트 추출 및 AI 요약",
    description="PDF 파일을 업로드하고 텍스트를 추출한 후 AI로 핵심 내용을 요약합니다."
)
async def upload_pdf(file: UploadFile = File(..., description="업로드할 PDF 파일 (최대 20MB)")):
    """
    PDF 파일을 업로드하고 AI 요약을 생성합니다.

    - **file**: PDF 파일 (최대 20MB)

    Returns:
        - filename: 파일명
        - page_count: 페이지 수
        - character_count: 추출된 텍스트 길이
        - extracted_text: 추출된 텍스트 (전체)
        - summary: AI가 생성한 한국어 요약 (3-5개 핵심 포인트)
        - processing_time: 처리 시간 (초)
    """
    start_time = time.time()
    temp_file_path = None

    try:
        # 1. 파일 타입 검증
        if not file.filename.lower().endswith('.pdf'):
            logger.warning(f"잘못된 파일 형식 시도: {file.filename}")
            raise HTTPException(
                status_code=400,
                detail="PDF 파일만 업로드 가능합니다."
            )

        # 2. 파일 크기 검증
        file.file.seek(0, 2)  # 파일 끝으로 이동
        file_size = file.file.tell()
        file.file.seek(0)  # 파일 처음으로 되돌리기

        if file_size > settings.max_file_size_bytes:
            logger.warning(f"파일 크기 초과: {file_size} bytes")
            raise HTTPException(
                status_code=413,
                detail=f"파일 크기는 {settings.max_file_size_mb}MB 이하여야 합니다."
            )

        logger.info(f"PDF 업로드 시작: {file.filename} ({file_size:,} bytes)")

        # 3. 임시 파일로 저장
        with tempfile.NamedTemporaryFile(delete=False, suffix='.pdf') as temp_file:
            temp_file_path = temp_file.name
            content = await file.read()
            temp_file.write(content)
            logger.info(f"임시 파일 저장: {temp_file_path}")

        # 4. PDF 텍스트 추출
        try:
            extracted_text, page_count = PDFExtractor.extract_text(temp_file_path)
        except ValueError as e:
            logger.error(f"텍스트 추출 실패: {str(e)}")
            raise HTTPException(status_code=422, detail=str(e))

        logger.info(
            f"텍스트 추출 완료: {file.filename} - "
            f"{page_count}페이지, {len(extracted_text)}자"
        )

        # 5. AI 요약 생성
        summary = None
        try:
            logger.info("AI 요약 생성 시작...")
            summary = AISummarizer.summarize(extracted_text)
            logger.info(f"AI 요약 생성 완료: {len(summary)}자")
        except Exception as e:
            logger.error(f"AI 요약 생성 실패: {str(e)}")
            # 요약 실패 시에도 추출된 텍스트는 반환
            summary = f"[요약 생성 실패] {str(e)}"

        # 6. 응답 생성
        processing_time = time.time() - start_time

        logger.info(
            f"처리 완료: {file.filename} - "
            f"{page_count}페이지, {len(extracted_text)}자, {processing_time:.2f}초"
        )

        return {
            "filename": file.filename,
            "page_count": page_count,
            "character_count": len(extracted_text),
            "extracted_text": extracted_text,
            "summary": summary,
            "processing_time": round(processing_time, 2)
        }

    except HTTPException:
        # FastAPI HTTPException은 그대로 전달
        raise

    except Exception as e:
        logger.error(f"예상치 못한 에러: {str(e)}", exc_info=True)
        raise HTTPException(
            status_code=500,
            detail="서버 오류가 발생했습니다."
        )

    finally:
        # 6. 임시 파일 삭제
        if temp_file_path and os.path.exists(temp_file_path):
            try:
                os.remove(temp_file_path)
                logger.info(f"임시 파일 삭제 완료: {temp_file_path}")
            except Exception as e:
                logger.error(f"임시 파일 삭제 실패: {str(e)}")


@router.get(
    "/health",
    response_model=dict,
    summary="헬스 체크",
    description="API 서버의 상태를 확인합니다."
)
async def health_check():
    """API 서버 헬스 체크"""
    return {
        "status": "healthy",
        "version": "1.0.0",
        "features": {
            "pdf_upload": True,
            "text_extraction": True,
            "ai_summarization": True  # OpenRouter API 연동 완료
        }
    }
