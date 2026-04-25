from __future__ import annotations

import os
from datetime import datetime, timezone

from openai import OpenAI

from .config import load_settings
from .delivery import send_email, upload_to_s3
from .podcast import dated_filename, generate_script, synthesize_audio
from .ranking import rank_items
from .sources import fetch_hn_ai, fetch_recent_rss


def main() -> None:
    settings = load_settings()
    if not settings.openai_api_key:
        raise RuntimeError("OPENAI_API_KEY is required")

    client = OpenAI(api_key=settings.openai_api_key)

    candidates = fetch_recent_rss(hours=24) + fetch_hn_ai(hours=24)
    if not candidates:
        raise RuntimeError("No recent items found in the last 24 hours")

    top_items = rank_items(candidates, top_n=settings.podcast_max_items)
    script = generate_script(client, settings.openai_summary_model, top_items)

    os.makedirs(settings.output_dir, exist_ok=True)
    file_name = dated_filename()
    audio_path = os.path.join(settings.output_dir, file_name)
    synthesize_audio(client, settings.openai_tts_model, settings.openai_tts_voice, script, audio_path)

    link = f"file://{os.path.abspath(audio_path)}"
    if settings.s3_bucket:
        link = upload_to_s3(audio_path, settings.s3_bucket, settings.aws_region)

    if all(
        [
            settings.smtp_host,
            settings.smtp_username,
            settings.smtp_password,
            settings.email_from,
            settings.email_to,
        ]
    ):
        today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
        subject = f"Your Daily AI Podcast - {today}"
        body = (
            "Your personalized AI daily briefing is ready.\n\n"
            f"Listen: {link}\n\n"
            f"Saved file: {os.path.abspath(audio_path)}"
        )
        send_email(
            smtp_host=settings.smtp_host or "",
            smtp_port=settings.smtp_port,
            smtp_username=settings.smtp_username or "",
            smtp_password=settings.smtp_password or "",
            from_email=settings.email_from or "",
            to_email=settings.email_to or "",
            subject=subject,
            body=body,
        )

    print(f"Podcast created: {audio_path}")
    print(f"Podcast link: {link}")


if __name__ == "__main__":
    main()
