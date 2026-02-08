"""
PDF 텍스트 추출 서비스
pdfplumber를 사용하여 PDF 파일에서 텍스트를 추출합니다.
"""
import pdfplumber
from typing import Tuple
import logging
import re

logger = logging.getLogger(__name__)


class PDFExtractor:
    """PDF에서 텍스트를 추출하는 서비스"""

    MIN_TEXT_LENGTH = 100  # 최소 텍스트 길이
    MAX_TEXT_LENGTH = 50000  # 최대 텍스트 길이 (AI API 입력 제한 고려)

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
                logger.info(f"PDF 열기 성공: {page_count}페이지")

                # 모든 페이지에서 텍스트 추출
                text_parts = []
                for i, page in enumerate(pdf.pages, 1):
                    text = page.extract_text()
                    if text:
                        text_parts.append(text)
                        logger.debug(f"페이지 {i}/{page_count}: {len(text)}자 추출")

                # 텍스트가 하나도 추출되지 않은 경우
                if not text_parts:
                    raise ValueError(
                        "이 PDF는 이미지로만 구성되어 있습니다. 텍스트 추출이 불가능합니다."
                    )

                # 텍스트 결합 및 전처리
                full_text = "\n\n".join(text_parts)
                full_text = PDFExtractor._preprocess_text(full_text)

                logger.info(f"전체 텍스트 추출 완료: {len(full_text)}자")

                # 텍스트 길이 검증
                if len(full_text) < PDFExtractor.MIN_TEXT_LENGTH:
                    raise ValueError(
                        f"문서의 텍스트가 너무 짧아 요약할 수 없습니다. "
                        f"(최소 {PDFExtractor.MIN_TEXT_LENGTH}자 필요, 현재 {len(full_text)}자)"
                    )

                # 텍스트 길이 제한
                if len(full_text) > PDFExtractor.MAX_TEXT_LENGTH:
                    logger.warning(
                        f"텍스트 길이가 {len(full_text)}자로 제한을 초과하여 "
                        f"{PDFExtractor.MAX_TEXT_LENGTH}자로 잘립니다."
                    )
                    full_text = full_text[:PDFExtractor.MAX_TEXT_LENGTH]

                return full_text, page_count

        except ValueError:
            # ValueError는 이미 의미있는 에러 메시지를 가지고 있으므로 그대로 전달
            raise

        except pdfplumber.pdfminer.pdfparser.PDFSyntaxError as e:
            logger.error(f"PDF 구문 오류: {str(e)}")
            raise ValueError("PDF 파일이 손상되었거나 지원하지 않는 형식입니다.")

        except Exception as e:
            logger.error(f"PDF 텍스트 추출 실패: {str(e)}")
            raise ValueError(f"PDF 파일을 읽을 수 없습니다: {str(e)}")

    @staticmethod
    def _preprocess_text(text: str) -> str:
        """
        추출된 텍스트를 전처리합니다.

        Args:
            text: 원본 텍스트

        Returns:
            전처리된 텍스트
        """
        # 연속된 공백을 하나로
        text = re.sub(r'[ \t]+', ' ', text)

        # 연속된 줄바꿈을 최대 2개로 제한 (문단 구분 유지)
        text = re.sub(r'\n{3,}', '\n\n', text)

        # 앞뒤 공백 제거
        text = text.strip()

        return text
