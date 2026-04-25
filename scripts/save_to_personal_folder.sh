#!/usr/bin/env bash
set -euo pipefail

if [[ $# -lt 1 ]]; then
  echo "Usage: $0 <destination-folder>"
  echo "Example: $0 ~/my_projects"
  exit 1
fi

DEST_ROOT="$1"
SRC_DIR="$(cd "$(dirname "$0")/.." && pwd)/daily_ai_podcast_project"
TIMESTAMP="$(date +%Y%m%d_%H%M%S)"
DEST_DIR="${DEST_ROOT%/}/daily_ai_podcast_project_${TIMESTAMP}"

mkdir -p "$DEST_ROOT"
cp -a "$SRC_DIR" "$DEST_DIR"

ARCHIVE_PATH="${DEST_ROOT%/}/daily_ai_podcast_project_${TIMESTAMP}.tar.gz"
tar -czf "$ARCHIVE_PATH" -C "$DEST_ROOT" "$(basename "$DEST_DIR")"

echo "Saved project copy to: $DEST_DIR"
echo "Created archive at: $ARCHIVE_PATH"
