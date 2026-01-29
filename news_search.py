"""
Google 뉴스 검색 모듈
- RSS: API 키 없이 Google News RSS 사용 (한국어)
- Custom Search: API 키 설정 시 주제별 검색 지원
"""
import re
import urllib.parse
from dataclasses import dataclass
from typing import Optional

import feedparser
import requests
from bs4 import BeautifulSoup


@dataclass
class NewsItem:
    """뉴스 한 건"""
    title: str
    link: str
    summary: str
    source: str
    published: str


def _clean_html(text: str) -> str:
    """HTML 태그 제거 및 텍스트 정리"""
    if not text:
        return ""
    soup = BeautifulSoup(text, "html.parser")
    return soup.get_text(separator=" ").strip()


def fetch_news_rss(query: Optional[str] = None, max_results: int = 10) -> list[NewsItem]:
    """
    Google News RSS로 뉴스 가져오기 (API 키 불필요)
    query가 None이면 한국 최신 뉴스, 있으면 검색어로 검색
    """
    if query and query.strip():
        # 검색어 인코딩
        encoded = urllib.parse.quote_plus(query.strip())
        url = f"https://news.google.com/rss/search?q={encoded}&hl=ko&gl=KR&ceid=KR:ko"
    else:
        url = "https://news.google.com/rss?hl=ko&gl=KR&ceid=KR:ko"

    feed = feedparser.parse(url)
    items: list[NewsItem] = []

    for entry in feed.entries[:max_results]:
        title = _clean_html(entry.get("title", ""))
        link = entry.get("link", "")
        summary = _clean_html(entry.get("summary", "")) or title
        # 출처: RSS에 따라 다름 (published_parsed 등)
        source = getattr(entry, "source", None)
        source_name = getattr(source, "title", "Google News") if source else "Google News"
        published = entry.get("published", "")

        items.append(
            NewsItem(
                title=title,
                link=link,
                summary=summary[:500] if len(summary) > 500 else summary,  # 요약 길이 제한
                source=source_name,
                published=published,
            )
        )

    return items


def fetch_news_custom_search(
    query: str, api_key: str, cx: str, max_results: int = 10
) -> list[NewsItem]:
    """
    Google Custom Search JSON API로 뉴스 검색 (API 키 필요)
    """
    base = "https://www.googleapis.com/customsearch/v1"
    params = {
        "key": api_key,
        "cx": cx,
        "q": query,
        "num": min(max_results, 10),
    }
    resp = requests.get(base, params=params, timeout=10)
    resp.raise_for_status()
    data = resp.json()

    items: list[NewsItem] = []
    for item in data.get("items", [])[:max_results]:
        snippet = item.get("snippet", "")
        # HTML 태그 제거
        snippet = re.sub(r"<[^>]+>", "", snippet)
        items.append(
            NewsItem(
                title=item.get("title", ""),
                link=item.get("link", ""),
                summary=snippet[:500] if len(snippet) > 500 else snippet,
                source=item.get("displayLink", "Web"),
                published="",
            )
        )
    return items
