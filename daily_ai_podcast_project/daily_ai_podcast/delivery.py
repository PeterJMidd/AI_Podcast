from __future__ import annotations

import os
import smtplib
from email.message import EmailMessage

import boto3


def upload_to_s3(file_path: str, bucket: str, region: str) -> str:
    key = os.path.basename(file_path)
    s3 = boto3.client("s3", region_name=region)
    s3.upload_file(
        Filename=file_path,
        Bucket=bucket,
        Key=key,
        ExtraArgs={"ContentType": "audio/mpeg"},
    )
    return f"https://{bucket}.s3.{region}.amazonaws.com/{key}"


def send_email(
    smtp_host: str,
    smtp_port: int,
    smtp_username: str,
    smtp_password: str,
    from_email: str,
    to_email: str,
    subject: str,
    body: str,
) -> None:
    msg = EmailMessage()
    msg["From"] = from_email
    msg["To"] = to_email
    msg["Subject"] = subject
    msg.set_content(body)

    with smtplib.SMTP(smtp_host, smtp_port) as server:
        server.starttls()
        server.login(smtp_username, smtp_password)
        server.send_message(msg)
