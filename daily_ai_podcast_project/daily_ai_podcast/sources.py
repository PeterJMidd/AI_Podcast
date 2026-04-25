from __future__ import annotations

from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime

import feedparser
import requests

from .models import ContentItem

AI_RSS_FEEDS: list[tuple[str, str]] = [
    ("OpenAI News", "https://openai.com/news/rss.xml"),
    ("Hugging Face Blog", "https://huggingface.co/blog/feed.xml"),
    ("Anthropic News", "https://www.anthropic.com/news/rss.xml"),
    ("Google DeepMind Blog", "https://deepmind.google/blog/rss.xml"),
    ("The Batch", "https://www.deeplearning.ai/the-batch/feed/"),
    ("Towards Data Science", "https://towardsdatascience.com/feed"),
    ("Latent Space", "https://www.latent.space/feed"),
    ("Lex Fridman Podcast", "https://lexfridman.com/feed/podcast/"),
    ("Latent Space Podcast", "https://www.latent.space/feed/podcast/"),
    ("YouTube: Two Minute Papers", "https://www.youtube.com/feeds/videos.xml?channel_id=UCbfYPyITQ-7l4upoX8nvctg"),
    ("YouTube: AI Explained", "https://www.youtube.com/feeds/videos.xml?channel_id=UCfzon__I9jWw4UHkTl9k8wQ"),
]

from .keywords import keyword_hits


def _to_utc(dt: datetime) -> datetime:
    if dt.tzinfo is None:
        return dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(timezone.utc)


def _extract_published(entry: dict) -> datetime | None:
    for key in ("published", "updated", "created"):
        if key in entry:
            try:
                return _to_utc(parsedate_to_datetime(entry[key]))
            except Exception:
                continue
    return None


def fetch_recent_rss(hours: int = 24) -> list[ContentItem]:
    cutoff = datetime.now(timezone.utc) - timedelta(hours=hours)
    items: list[ContentItem] = []

    for source_name, url in AI_RSS_FEEDS:
        parsed = feedparser.parse(url)
        for entry in parsed.entries:
            published = _extract_published(entry)
            if not published or published < cutoff:
                continue
            title = entry.get("title", "Untitled")
            link = entry.get("link", "")
            summary = entry.get("summary", "")
            items.append(
                ContentItem(
                    title=title,
                    url=link,
                    source=source_name,
                    published_at=published,
                    summary=summary,
                )
            )
    return items


def fetch_hn_ai(hours: int = 24) -> list[ContentItem]:
    cutoff = datetime.now(timezone.utc) - timedelta(hours=hours)
    now = datetime.now(timezone.utc)
    unix_cutoff = int(cutoff.timestamp())

    query = (
        "https://hn.algolia.com/api/v1/search_by_date?"
        "query=AI%20OR%20LLM%20OR%20agents&tags=story&hitsPerPage=100"
    )
    response = requests.get(query, timeout=20)
    response.raise_for_status()
    data = response.json()

    items: list[ContentItem] = []
    for hit in data.get("hits", []):
        created_at_i = hit.get("created_at_i")
        if not created_at_i or created_at_i < unix_cutoff:
            continue
        title = hit.get("title") or "Untitled"
        url = hit.get("url") or f"https://news.ycombinator.com/item?id={hit.get('objectID')}"
        published = datetime.fromtimestamp(created_at_i, tz=timezone.utc)

        age_hours = max((now - published).total_seconds() / 3600.0, 0.1)
        points = float(hit.get("points") or 0)
        comments = float(hit.get("num_comments") or 0)
        engagement = points + (comments * 0.6)

        items.append(
            ContentItem(
                title=title,
                url=url,
                source="Hacker News",
                published_at=published,
                summary=(hit.get("story_text") or "")[:1000],
                engagement={"points": points, "comments": comments, "engagement": engagement, "age_hours": age_hours},
            )
        )

    return items

