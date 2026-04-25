#!/usr/bin/env bash
set -euo pipefail

# Usage:
#   ./scripts/run_and_save_to_personal_folder.sh <destination-folder> [--skip-run]
# Example:
#   ./scripts/run_and_save_to_personal_folder.sh ~/my_personal_folder
#   ./scripts/run_and_save_to_personal_folder.sh ~/my_personal_folder --skip-run

if [[ $# -lt 1 ]]; then
  echo "Usage: $0 <destination-folder> [--skip-run]"
  exit 1
fi

DEST_ROOT="$1"
SKIP_RUN="${2:-}"
REPO_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
PROJECT_DIR="$REPO_ROOT/daily_ai_podcast_project"
TIMESTAMP="$(date +%Y%m%d_%H%M%S)"
EXPORT_DIR="${DEST_ROOT%/}/daily_ai_podcast_project_${TIMESTAMP}"
ARCHIVE_PATH="${DEST_ROOT%/}/daily_ai_podcast_project_${TIMESTAMP}.tar.gz"

if [[ "$SKIP_RUN" != "--skip-run" ]]; then
  echo "Running pipeline first (this requires .env + API credentials)..."
  (
    cd "$PROJECT_DIR"
    python -m daily_ai_podcast.generate_podcast
  )
else
  echo "Skipping pipeline run."
fi

mkdir -p "$DEST_ROOT"
cp -a "$PROJECT_DIR" "$EXPORT_DIR"
tar -czf "$ARCHIVE_PATH" -C "$DEST_ROOT" "$(basename "$EXPORT_DIR")"

echo "Done."
echo "Project copy: $EXPORT_DIR"
echo "Archive: $ARCHIVE_PATH"
