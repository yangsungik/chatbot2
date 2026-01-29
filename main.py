"""
Google 검색 기반 뉴스 10개 요약 챗봇
- 주제를 입력하면 해당 주제 뉴스 10건을 검색해 요약해서 보여줍니다.
- 주제 없이 엔터만 치면 한국 최신 뉴스 10건을 보여줍니다.
- 제미나이(Gemini) API 키를 설정하면 수집한 뉴스를 제미나이로 요약해 대체합니다.
"""
import os

from dotenv import load_dotenv

from news_search import (
    NewsItem,
    fetch_news_custom_search,
    fetch_news_rss,
)

load_dotenv()

def _env(key: str, default: str = "") -> str:
    """환경 변수 읽기. 로그/출력에는 절대 사용하지 말 것."""
    return os.environ.get(key, default) or ""


GOOGLE_API_KEY = _env("GOOGLE_API_KEY")
GOOGLE_CX = _env("GOOGLE_CX")
GEMINI_API_KEY = _env("GEMINI_API_KEY")
NEWS_COUNT = 10


def format_news_summary(news_list: list[NewsItem], topic: str | None) -> str:
    """뉴스 목록을 읽기 쉬운 요약 텍스트로 포맷"""
    if topic and topic.strip():
        header = f"📌 '{topic.strip()}' 관련 뉴스 {len(news_list)}건 요약\n"
    else:
        header = f"📌 한국 최신 뉴스 {len(news_list)}건 요약\n"
    header += "=" * 50 + "\n\n"

    lines = []
    for i, n in enumerate(news_list, 1):
        lines.append(f"【{i}】 {n.title}")
        lines.append(f"    요약: {n.summary}")
        if n.source:
            lines.append(f"    출처: {n.source}")
        if n.published:
            lines.append(f"    일시: {n.published}")
        lines.append(f"    링크: {n.link}")
        lines.append("")

    return header + "\n".join(lines)


def get_news_10(query: str | None) -> list[NewsItem]:
    """뉴스 10건 조회 (RSS 우선, API 키 있으면 Custom Search 사용 가능)"""
    if GOOGLE_API_KEY and GOOGLE_CX and query and query.strip():
        try:
            return fetch_news_custom_search(query, GOOGLE_API_KEY, GOOGLE_CX, NEWS_COUNT)
        except Exception:
            pass
    return fetch_news_rss(query=query, max_results=NEWS_COUNT)


def get_news_summarized(query: str | None) -> list[NewsItem]:
    """뉴스 10건 조회 후 제미나이 키가 있으면 요약·대체하여 반환 (웹/CLI 공용)"""
    news_list = get_news_10(query)
    if not news_list:
        return []
    if GEMINI_API_KEY:
        from gemini_summarizer import summarize_with_gemini
        news_list = summarize_with_gemini(GEMINI_API_KEY, news_list)
    return news_list


def run_chatbot():
    """챗봇 대화 루프"""
    print("\n" + "=" * 50)
    print("  🔍 Google 뉴스 요약 챗봇 (뉴스 10건 요약)")
    print("=" * 50)
    print("\n사용법:")
    print("  - 주제 입력 → 해당 주제 뉴스 10건 요약")
    print("  - 빈 입력(엔터) → 한국 최신 뉴스 10건")
    if GEMINI_API_KEY:
        print("  - 제미나이(Gemini)로 수집 뉴스 요약·대체 사용 중")
    else:
        print("  - .env에 GEMINI_API_KEY 설정 시 제미나이 요약 사용 가능")
    print("  - '종료' 또는 'quit' 입력 → 프로그램 종료")
    print()

    while True:
        try:
            user_input = input("주제를 입력하세요 (엔터: 최신뉴스): ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n종료합니다.")
            break

        if user_input.lower() in ("종료", "quit", "exit", "q"):
            print("봇을 종료합니다. 이용해 주셔서 감사합니다.")
            break

        topic = user_input if user_input else None
        print("\n⏳ 뉴스를 검색하고 있어요...\n")

        try:
            if GEMINI_API_KEY:
                print("⏳ 제미나이로 요약 중...\n")
            news_list = get_news_summarized(topic)
            if not news_list:
                print("해당 주제의 뉴스를 찾지 못했어요. 다른 검색어를 시도해 보세요.\n")
                continue
            text = format_news_summary(news_list, topic)
            print(text)
        except Exception:
            print("오류가 발생했어요. (API 키·네트워크를 확인해 주세요.)\n")


if __name__ == "__main__":
    run_chatbot()
