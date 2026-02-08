"""
환경 설정 관리 모듈
.env 파일에서 환경 변수를 로드하고 설정을 관리합니다.
"""
from pydantic_settings import BaseSettings
from typing import List
from pathlib import Path


class Settings(BaseSettings):
    """애플리케이션 설정"""

    # OpenRouter API 설정
    openrouter_api_key: str
    text_model: str = "upstage/solar-pro-3:free"
    image_model: str = "openrouter/auto"

    # 개발 모드
    mock_mode: bool = False

    # API 설정
    api_timeout: int = 30
    max_file_size_mb: int = 20

    # CORS 설정
    allowed_origins: str = "http://localhost:5173,http://localhost:3000"

    @property
    def max_file_size_bytes(self) -> int:
        """최대 파일 크기를 바이트로 반환"""
        return self.max_file_size_mb * 1024 * 1024

    @property
    def origins_list(self) -> List[str]:
        """허용된 Origin 목록을 반환"""
        return [origin.strip() for origin in self.allowed_origins.split(",")]

    class Config:
        # .env 파일 경로 설정 (backend 폴더의 상위 디렉토리)
        env_file = str(Path(__file__).parent.parent.parent / ".env")
        case_sensitive = False


# 싱글톤 설정 인스턴스
settings = Settings()
