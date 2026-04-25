#!/usr/bin/env bash
set -euo pipefail

repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

printf 'Repo root: %s\n' "$repo_root"
printf 'Project folder: %s\n' "$repo_root/daily_ai_podcast_project"
printf 'Personal copy folder: %s\n' "$repo_root/PERSONAL_COPY_FOLDER"
printf 'Temp exports folder: %s\n' "$repo_root/temp_drop_exports"

for p in \
  "$repo_root/daily_ai_podcast_project" \
  "$repo_root/PERSONAL_COPY_FOLDER" \
  "$repo_root/temp_drop_exports"; do
  if [ -e "$p" ]; then
    printf '[exists] %s\n' "$p"
  else
    printf '[missing] %s\n' "$p"
  fi
done
