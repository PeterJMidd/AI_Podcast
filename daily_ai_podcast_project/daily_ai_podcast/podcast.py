from __future__ import annotations

import os
from datetime import datetime, timezone

from openai import OpenAI

from .models import ContentItem


def build_prompt(items: list[ContentItem]) -> str:
    lines = []
    for idx, item in enumerate(items, 1):
        lines.append(
            f"{idx}. {item.title}\n"
            f"   Source: {item.source}\n"
            f"   URL: {item.url}\n"
            f"   Published: {item.published_at.isoformat()}\n"
            f"   Score: {item.score:.3f}\n"
            f"   Notes: {item.summary[:600]}"
        )
    joined = "\n\n".join(lines)
    return (
        "Create a 8-12 minute daily AI briefing podcast script. "
        "Audience: technical professional. Tone: concise, practical, insightful. "
        "Include sections: top headlines, coding/agentic AI tooling updates, "
        "data & infra updates, and what to watch next. "
        "For each key item include 1 line on why it matters. "
        "End with 3 actionable takeaways.\n\n"
        f"Items:\n{joined}"
    )


def generate_script(client: OpenAI, model: str, items: list[ContentItem]) -> str:
    prompt = build_prompt(items)
    response = client.responses.create(
        model=model,
        input=[
            {"role": "system", "content": "You are an expert AI news editor and podcast writer."},
            {"role": "user", "content": prompt},
        ],
        temperature=0.4,
    )
    return response.output_text.strip()


def synthesize_audio(client: OpenAI, model: str, voice: str, script: str, output_path: str) -> None:
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with client.audio.speech.with_streaming_response.create(
        model=model,
        voice=voice,
        input=script,
        format="mp3",
    ) as response:
        response.stream_to_file(output_path)


def dated_filename(prefix: str = "daily_ai_podcast") -> str:
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    return f"{prefix}_{stamp}.mp3"
