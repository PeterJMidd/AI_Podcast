from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class ContentItem:
    title: str
    url: str
    source: str
    published_at: datetime
    summary: str = ""
    score: float = 0.0
    engagement: dict[str, float] = field(default_factory=dict)
