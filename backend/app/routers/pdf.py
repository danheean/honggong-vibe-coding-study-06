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
    },
    summary="PDF 파일 업로드 및 텍스트 추출",
    description="PDF 파일을 업로드하고 텍스트를 추출합니다. (AI 요약은 다음 단계에서 구현)"
)
async def upload_pdf(file: UploadFile = File(..., description="업로드할 PDF 파일 (최대 20MB)")):
    """
    PDF 파일을 업로드하고 텍스트를 추출합니다.

    - **file**: PDF 파일 (최대 20MB)

    Returns:
        - filename: 파일명
        - page_count: 페이지 수
        - text_length: 추출된 텍스트 길이
        - text_preview: 텍스트 미리보기 (처음 500자)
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

        # 5. 응답 생성
        processing_time = time.time() - start_time

        logger.info(
            f"처리 완료: {file.filename} - "
            f"{page_count}페이지, {len(extracted_text)}자, {processing_time:.2f}초"
        )

        return {
            "filename": file.filename,
            "page_count": page_count,
            "text_length": len(extracted_text),
            "text_preview": extracted_text[:500] + ("..." if len(extracted_text) > 500 else ""),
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
            "ai_summarization": False  # 다음 단계에서 구현
        }
    }
