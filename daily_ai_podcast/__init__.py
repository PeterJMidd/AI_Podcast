"""Compatibility namespace package.

Allows running `python -m daily_ai_podcast.generate_podcast` from the repo root
while implementation modules live in `daily_ai_podcast_project/daily_ai_podcast`.
"""

from pathlib import Path
from pkgutil import extend_path

__path__ = extend_path(__path__, __name__)  # type: ignore[name-defined]
_impl_path = Path(__file__).resolve().parent.parent / "daily_ai_podcast_project" / "daily_ai_podcast"
if _impl_path.exists():
    __path__.append(str(_impl_path))  # type: ignore[attr-defined]
