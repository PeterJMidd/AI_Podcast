# Daily Personalized AI Podcast

Build a daily personalized AI briefing from the **last 24 hours** of high-signal AI/coding/agentic/data-tooling content, generate a podcast-style MP3, and email yourself a listening link each morning.

---

## 1) What this project does

On each run, the pipeline:
1. Pulls recent items from curated RSS feeds + Hacker News AI-related stories.
2. Keeps only items published in the last 24 hours.
3. Ranks items by freshness, engagement, source quality, and AI relevance.
4. Generates a podcast script with OpenAI.
5. Synthesizes an MP3 briefing.
6. Optionally uploads to S3 and emails you a link.

---

## 2) Prerequisites

- Python 3.10+
- OpenAI API key
- (Optional) SMTP credentials if you want email delivery
- (Optional) AWS credentials + S3 bucket for public/private link hosting

---

## 3) Step-by-step setup (first time)

### Step 1 — Clone and enter repo

```bash
git clone <your-repo-url>
cd AI_Podcast
```

### Step 2 — Create virtual environment

```bash
python -m venv .venv
source .venv/bin/activate
```

### Step 3 — Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4 — Create `.env`

```bash
cp .env.example .env
```

Then open `.env` and fill at least:

```env
OPENAI_API_KEY=your_key_here
```

To enable morning email delivery, also set:

```env
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USERNAME=you@example.com
SMTP_PASSWORD=your_smtp_or_app_password
EMAIL_FROM=you@example.com
EMAIL_TO=you@example.com
```

To send a cloud link (instead of local file path), set:

```env
S3_BUCKET=your-bucket
AWS_REGION=us-east-1
AWS_ACCESS_KEY_ID=...
AWS_SECRET_ACCESS_KEY=...
```

---

## 4) Run once manually

```bash
python -m daily_ai_podcast.generate_podcast
```

Expected output:
- A new MP3 in `./output` (or your `OUTPUT_DIR`)
- Console output with podcast path and link
- If SMTP is configured, an email with the listening link

---

## 5) Schedule overnight (daily automation)

### Option A — Cron on Linux/macOS

Edit cron:

```bash
crontab -e
```

Add (example: run every day at **03:00** local server time):

```cron
0 3 * * * cd /workspace/AI_Podcast && /workspace/AI_Podcast/.venv/bin/python -m daily_ai_podcast.generate_podcast >> /workspace/AI_Podcast/podcast.log 2>&1
```

### Option B — Systemd timer (recommended on Linux servers)

Use cron first for speed; move to a timer if you want stronger observability/restart policies.

---

## 6) Verify next morning

- Check MP3 exists in `output/`
- Check `podcast.log` for `Podcast created:`
- Check inbox for `Your Daily AI Podcast - YYYY-MM-DD`

---

## 7) Personalization tips

- Edit `AI_RSS_FEEDS` in `daily_ai_podcast/sources.py` to add/remove your favorite channels.
- Increase/decrease `PODCAST_MAX_ITEMS` in `.env`.
- Change `OPENAI_TTS_VOICE` to fit your preferred listening style.

---

## 8) Troubleshooting

### `OPENAI_API_KEY is required`
Set `OPENAI_API_KEY` in `.env`.

### No email received
Verify SMTP host/port/login and make sure your provider allows SMTP app passwords.

### Link points to local file
Set S3 variables to upload and return an S3 URL.

### No recent items found
This can happen during low-news windows or if upstream feeds are temporarily unavailable.

---

## 9) Environment variables reference

See `.env.example` for the full list.

- Required: `OPENAI_API_KEY`
- Optional delivery: `SMTP_*`, `EMAIL_FROM`, `EMAIL_TO`, `S3_*`, `AWS_*`
- Tuning: `PODCAST_MAX_ITEMS`, `OUTPUT_DIR`, `OPENAI_SUMMARY_MODEL`, `OPENAI_TTS_MODEL`, `OPENAI_TTS_VOICE`


## PowerShell save helper

From inside `daily_ai_podcast_project/` on Windows:

```powershell
.\scripts\run_and_save_to_personal_folder.ps1 -DestinationFolder "$HOME\Documents\MyPodcastFiles" -SkipRun
```


## PowerShell fallback (no script file required)

If script files are missing, run the PowerShell commands in root `README.md` under this section.
