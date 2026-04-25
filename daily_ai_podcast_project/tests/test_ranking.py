from datetime import datetime, timedelta, timezone

from daily_ai_podcast.models import ContentItem
from daily_ai_podcast.ranking import rank_items, score_item


def test_score_prefers_new_and_relevant_item() -> None:
    now = datetime.now(timezone.utc)
    fresh = ContentItem(
        title="New agentic AI coding tools launch",
        url="https://example.com/new",
        source="Hacker News",
        published_at=now - timedelta(hours=1),
        summary="agents coding developer workflows",
        engagement={"engagement": 120},
    )
    old = ContentItem(
        title="General tech post",
        url="https://example.com/old",
        source="Unknown",
        published_at=now - timedelta(hours=23),
        summary="",
        engagement={"engagement": 0},
    )

    assert score_item(fresh, now=now) > score_item(old, now=now)


def test_rank_items_returns_top_n() -> None:
    now = datetime.now(timezone.utc)
    items = [
        ContentItem(
            title=f"AI item {i}",
            url=f"https://example.com/{i}",
            source="Hacker News",
            published_at=now - timedelta(hours=i),
            summary="ai tool",
            engagement={"engagement": float(i * 10)},
        )
        for i in range(20)
    ]

    top = rank_items(items, top_n=5)
    assert len(top) == 5
    assert top[0].score >= top[-1].score
