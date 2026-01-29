"""
제미나이(Gemini) API를 이용한 뉴스 요약
- 수집한 뉴스의 제목·본문 요약을 Gemini로 다시 요약해 대체합니다.
- api_key는 호출부에서 환경 변수로만 전달하고, 로그·예외·응답에는 절대 포함하지 않음.
"""
from news_search import NewsItem


def summarize_with_gemini(
    api_key: str,  # 환경 변수 값. 로그/출력에 사용 금지.
    news_list: list[NewsItem],
    model: str = "gemini-2.0-flash",
    max_summary_length: int = 200,
) -> list[NewsItem]:
    """
    뉴스 목록 각 건을 제미나이로 요약한 새 NewsItem 목록을 반환합니다.
    API 키가 없거나 오류 시 원본 summary를 유지한 채 반환합니다.
    """
    try:
        from google import genai
    except ImportError:
        return news_list

    client = genai.Client(api_key=api_key)
    result: list[NewsItem] = []

    for item in news_list:
        prompt = _build_summary_prompt(item, max_summary_length)
        try:
            response = client.models.generate_content(
                model=model,
                contents=prompt,
            )
            new_summary = _extract_text(response).strip() or item.summary
            if len(new_summary) > 500:
                new_summary = new_summary[:497] + "..."
        except Exception:
            new_summary = item.summary

        result.append(
            NewsItem(
                title=item.title,
                link=item.link,
                summary=new_summary,
                source=item.source,
                published=item.published,
            )
        )

    return result


def _build_summary_prompt(item: NewsItem, max_len: int) -> str:
    """요약용 프롬프트 생성"""
    return f"""다음 뉴스 기사를 {max_len}자 이내로 핵심만 간결히 요약해 주세요. 요약만 출력하고 다른 말은 하지 마세요.

제목: {item.title}

내용:
{item.summary}

요약:"""


def _extract_text(response) -> str:
    """Gemini 응답에서 텍스트 추출 (SDK 버전 차이 대응)"""
    if hasattr(response, "text") and response.text:
        return response.text
    if hasattr(response, "candidates") and response.candidates:
        c = response.candidates[0]
        if hasattr(c, "content") and c.content and hasattr(c.content, "parts"):
            for part in c.content.parts:
                if hasattr(part, "text") and part.text:
                    return part.text
    return ""
