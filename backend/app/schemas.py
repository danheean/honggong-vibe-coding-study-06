"""
Pydantic 스키마 정의
API 요청/응답 데이터 모델을 정의합니다.
"""
from pydantic import BaseModel, Field
from typing import Optional


class SummarizeResponse(BaseModel):
    """PDF 요약 API 응답 모델"""

    filename: str = Field(..., description="업로드된 PDF 파일명")
    page_count: int = Field(..., description="PDF 페이지 수")
    summary: str = Field(..., description="AI가 생성한 요약 텍스트")
    processing_time: float = Field(..., description="처리 시간 (초)")

    class Config:
        json_schema_extra = {
            "example": {
                "filename": "sample.pdf",
                "page_count": 10,
                "summary": "• 첫 번째 핵심 요점\n• 두 번째 핵심 요점\n• 세 번째 핵심 요점",
                "processing_time": 8.5
            }
        }


class ErrorResponse(BaseModel):
    """에러 응답 모델"""

    error: str = Field(..., description="에러 메시지")
    detail: Optional[str] = Field(None, description="에러 상세 정보")

    class Config:
        json_schema_extra = {
            "example": {
                "error": "PDF 파일을 읽을 수 없습니다.",
                "detail": "File is corrupted or encrypted"
            }
        }


class HealthResponse(BaseModel):
    """헬스 체크 응답 모델"""

    status: str = Field(..., description="서비스 상태")
    version: str = Field(..., description="API 버전")
