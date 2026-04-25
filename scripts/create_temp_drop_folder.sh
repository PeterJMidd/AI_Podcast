#!/usr/bin/env bash
set -euo pipefail

repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
base_out="${1:-$repo_root/temp_drop_exports}"
ts="$(date +%Y%m%d_%H%M%S)"
out_dir="$base_out/AI_Podcast_drop_${ts}"
zip_path="$base_out/AI_Podcast_drop_${ts}.zip"

mkdir -p "$out_dir"

if [ -d "$repo_root/PERSONAL_COPY_FOLDER" ]; then
  cp -a "$repo_root/PERSONAL_COPY_FOLDER" "$out_dir/"
fi
if [ -d "$repo_root/daily_ai_podcast_project" ]; then
  cp -a "$repo_root/daily_ai_podcast_project" "$out_dir/"
fi
if [ -f "$repo_root/README.md" ]; then
  cp -a "$repo_root/README.md" "$out_dir/"
fi

(
  cd "$base_out"
  zip -qr "$(basename "$zip_path")" "$(basename "$out_dir")"
)

echo "Saved folder: $out_dir"
echo "Saved zip:    $zip_path"
