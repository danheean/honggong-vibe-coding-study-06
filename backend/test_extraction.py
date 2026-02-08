#!/usr/bin/env python3
"""
PDF 텍스트 추출 테스트 스크립트
샘플 PDF 파일로 텍스트 추출 기능을 테스트합니다.
"""
import sys
from pathlib import Path

# 프로젝트 루트를 Python path에 추가
sys.path.insert(0, str(Path(__file__).parent))

from app.services.pdf_extractor import PDFExtractor


def main():
    # 샘플 PDF 파일 경로
    sample_pdf = Path(__file__).parent.parent / "docs" / "sample" / "sample.pdf"

    if not sample_pdf.exists():
        print(f"❌ 샘플 PDF 파일을 찾을 수 없습니다: {sample_pdf}")
        return 1

    print("=" * 60)
    print("PDF 텍스트 추출 테스트")
    print("=" * 60)
    print(f"파일: {sample_pdf.name}")
    print(f"크기: {sample_pdf.stat().st_size / (1024*1024):.2f} MB")
    print()

    try:
        # 텍스트 추출
        print("텍스트 추출 중...")
        text, page_count = PDFExtractor.extract_text(str(sample_pdf))

        print(f"✓ 추출 성공!")
        print(f"  - 페이지 수: {page_count}")
        print(f"  - 텍스트 길이: {len(text):,}자")
        print()
        print("-" * 60)
        print("텍스트 미리보기 (처음 500자):")
        print("-" * 60)
        print(text[:500])
        print("...")
        print("-" * 60)
        print()
        print("✅ 테스트 성공!")
        return 0

    except Exception as e:
        print(f"❌ 테스트 실패: {str(e)}")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == "__main__":
    exit(main())
