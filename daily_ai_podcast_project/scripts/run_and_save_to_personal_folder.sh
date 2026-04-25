#!/usr/bin/env bash
set -euo pipefail

if [[ $# -lt 1 ]]; then
  echo "Usage: $0 <destination-folder> [--skip-run]"
  exit 1
fi

DEST_ROOT="$1"
SKIP_RUN="${2:-}"
PROJECT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
TIMESTAMP="$(date +%Y%m%d_%H%M%S)"
EXPORT_DIR="${DEST_ROOT%/}/daily_ai_podcast_project_${TIMESTAMP}"
ARCHIVE_PATH="${DEST_ROOT%/}/daily_ai_podcast_project_${TIMESTAMP}.tar.gz"

if [[ "$SKIP_RUN" != "--skip-run" ]]; then
  (
    cd "$PROJECT_DIR"
    python -m daily_ai_podcast.generate_podcast
  )
fi

mkdir -p "$DEST_ROOT"
cp -a "$PROJECT_DIR" "$EXPORT_DIR"
tar -czf "$ARCHIVE_PATH" -C "$DEST_ROOT" "$(basename "$EXPORT_DIR")"

echo "Project copy: $EXPORT_DIR"
echo "Archive: $ARCHIVE_PATH"
