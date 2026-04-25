from __future__ import annotations

import os
from dataclasses import dataclass

from dotenv import load_dotenv


@dataclass(frozen=True)
class Settings:
    openai_api_key: str
    smtp_host: str | None
    smtp_port: int
    smtp_username: str | None
    smtp_password: str | None
    email_from: str | None
    email_to: str | None
    s3_bucket: str | None
    aws_region: str
    podcast_max_items: int
    output_dir: str
    openai_summary_model: str
    openai_tts_model: str
    openai_tts_voice: str



def load_settings() -> Settings:
    load_dotenv()
    return Settings(
        openai_api_key=os.getenv("OPENAI_API_KEY", ""),
        smtp_host=os.getenv("SMTP_HOST"),
        smtp_port=int(os.getenv("SMTP_PORT", "587")),
        smtp_username=os.getenv("SMTP_USERNAME"),
        smtp_password=os.getenv("SMTP_PASSWORD"),
        email_from=os.getenv("EMAIL_FROM"),
        email_to=os.getenv("EMAIL_TO"),
        s3_bucket=os.getenv("S3_BUCKET"),
        aws_region=os.getenv("AWS_REGION", "us-east-1"),
        podcast_max_items=int(os.getenv("PODCAST_MAX_ITEMS", "12")),
        output_dir=os.getenv("OUTPUT_DIR", "./output"),
        openai_summary_model=os.getenv("OPENAI_SUMMARY_MODEL", "gpt-4.1-mini"),
        openai_tts_model=os.getenv("OPENAI_TTS_MODEL", "gpt-4o-mini-tts"),
        openai_tts_voice=os.getenv("OPENAI_TTS_VOICE", "alloy"),
    )
