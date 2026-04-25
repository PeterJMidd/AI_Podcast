from __future__ import annotations

from datetime import datetime, timezone
from urllib.parse import urlparse

from .models import ContentItem
from .keywords import keyword_hits

SOURCE_WEIGHTS = {
    "Hacker News": 1.2,
    "OpenAI News": 1.3,
    "Anthropic News": 1.2,
    "Google DeepMind Blog": 1.2,
    "Hugging Face Blog": 1.1,
    "YouTube": 1.0,
    "Podcast": 0.95,
}


def _source_weight(source: str) -> float:
    for key, weight in SOURCE_WEIGHTS.items():
        if key.lower() in source.lower():
            return weight
    return 1.0


def score_item(item: ContentItem, now: datetime | None = None) -> float:
    now = now or datetime.now(timezone.utc)
    age_hours = max((now - item.published_at).total_seconds() / 3600.0, 0.1)
    freshness = max(0.0, 24.0 - age_hours) / 24.0

    engagement = float(item.engagement.get("engagement", 0.0))
    engagement_norm = min(1.0, engagement / 200.0)

    relevance = min(1.0, keyword_hits(f"{item.title} {item.summary}") / 6.0)
    domain_bonus = 0.05 if urlparse(item.url).netloc else 0.0

    score = (
        0.4 * freshness
        + 0.25 * relevance
        + 0.2 * engagement_norm
        + 0.1 * _source_weight(item.source)
        + domain_bonus
    )
    return round(score, 6)


def rank_items(items: list[ContentItem], top_n: int = 12) -> list[ContentItem]:
    for item in items:
        item.score = score_item(item)
    return sorted(items, key=lambda i: i.score, reverse=True)[:top_n]
