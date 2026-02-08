"""
AI 요약 서비스
OpenRouter API를 사용하여 텍스트를 한국어로 요약합니다.
"""
import requests
import logging
from app.config import settings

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
            요약된 텍스트 (한국어, 3-5개 불릿 포인트)

        Raises:
            Exception: API 호출 실패 시
        """
        try:
            # API 키 확인
            if not settings.openrouter_api_key:
                raise Exception("OPENROUTER_API_KEY가 설정되지 않았습니다.")

            # 프롬프트 생성
            prompt = AISummarizer.SUMMARIZE_PROMPT_TEMPLATE.format(text=text)

            # API 요청 헤더
            headers = {
                "Authorization": f"Bearer {settings.openrouter_api_key}",
                "Content-Type": "application/json",
                "HTTP-Referer": "https://study-06.local",
                "X-Title": "AI PDF Summarizer"
            }

            # API 요청 페이로드
            payload = {
                "model": settings.text_model,
                "messages": [
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                "temperature": 0.3,  # 일관성 있는 요약을 위해 낮은 값
                "max_tokens": 2000,  # reasoning 모델을 위해 충분한 토큰 할당
            }

            logger.info(f"OpenRouter API 요청 시작: model={settings.text_model}")

            # API 호출
            response = requests.post(
                AISummarizer.OPENROUTER_URL,
                headers=headers,
                json=payload,
                timeout=settings.api_timeout
            )

            # HTTP 에러 체크
            response.raise_for_status()
            result = response.json()

            # 디버깅: 응답 구조 확인
            logger.debug(f"API 응답 키: {result.keys()}")

            # 응답에서 요약 텍스트 추출
            if "choices" not in result or len(result["choices"]) == 0:
                logger.error(f"응답에 choices가 없거나 비어있음: {result}")
                raise Exception("API 응답 형식이 올바르지 않습니다.")

            message = result["choices"][0]["message"]

            # content 필드 우선 확인
            summary = message.get("content", "")

            # reasoning 모델의 경우 다른 필드도 확인
            if not summary:
                # reasoning 필드 확인
                if "reasoning" in message:
                    summary = message["reasoning"]
                    logger.info("reasoning 필드에서 요약 추출")
                # reasoning_details 필드 확인 (일부 모델)
                elif "reasoning_details" in message and isinstance(message["reasoning_details"], list):
                    texts = [detail.get("text", "") for detail in message["reasoning_details"]]
                    summary = "\n".join(filter(None, texts))
                    logger.info("reasoning_details 필드에서 요약 추출")

            if not summary:
                logger.error(f"요약 내용이 비어있음. 전체 응답: {result}")
                raise Exception("요약 내용이 생성되지 않았습니다.")

            summary = summary.strip()
            logger.info(f"요약 생성 성공: {len(summary)}자")
            return summary

        except requests.exceptions.Timeout:
            logger.error("OpenRouter API 타임아웃")
            raise Exception("요약 생성 시간 초과. 다시 시도해주세요.")

        except requests.exceptions.HTTPError as e:
            logger.error(f"OpenRouter API HTTP 에러: {e.response.status_code} - {e.response.text}")
            if e.response.status_code == 401:
                raise Exception("API 키가 유효하지 않습니다.")
            elif e.response.status_code == 429:
                raise Exception("API 호출 한도를 초과했습니다. 잠시 후 다시 시도해주세요.")
            else:
                raise Exception("일시적인 오류가 발생했습니다. 잠시 후 다시 시도해주세요.")

        except requests.exceptions.RequestException as e:
            logger.error(f"OpenRouter API 요청 실패: {str(e)}")
            raise Exception("네트워크 오류가 발생했습니다. 연결을 확인해주세요.")

        except (KeyError, IndexError) as e:
            logger.error(f"OpenRouter API 응답 파싱 실패: {str(e)}")
            logger.error(f"응답 내용: {result if 'result' in locals() else 'N/A'}")
            raise Exception("요약 생성에 실패했습니다. 다시 시도해주세요.")

        except Exception as e:
            logger.error(f"예상치 못한 에러: {str(e)}", exc_info=True)
            raise
