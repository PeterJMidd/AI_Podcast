# AI Podcast Project Files

All project files are organized under:

- `daily_ai_podcast_project/`

## Quick answer: run it and save to your personal folder

From the repo root:

```bash
./scripts/run_and_save_to_personal_folder.sh ~/my_personal_folder
```

This will:
1. Run the podcast generator (`python -m daily_ai_podcast.generate_podcast`).
2. Copy all project files to your folder.
3. Create a timestamped `.tar.gz` archive in your folder.

If you only want to save files (without running generation):

```bash
./scripts/run_and_save_to_personal_folder.sh ~/my_personal_folder --skip-run
```

## If you want manual steps instead

```bash
# 1) Run (optional)
cd daily_ai_podcast_project
python -m daily_ai_podcast.generate_podcast
cd ..

# 2) Save copy
a="$(date +%Y%m%d_%H%M%S)"
cp -a daily_ai_podcast_project "~/my_personal_folder/daily_ai_podcast_project_$a"

# 3) Archive
tar -czf "~/my_personal_folder/daily_ai_podcast_project_$a.tar.gz" -C ~/my_personal_folder "daily_ai_podcast_project_$a"
```

## Existing helper

You can also use:

```bash
./scripts/save_to_personal_folder.sh ~/my_personal_folder
```


## PowerShell (Windows) specific steps

1. Open **PowerShell** and go to the repo folder:

```powershell
cd C:\path\to\AI_Podcast
```

2. Allow script execution for your current user (one-time):

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

3. Run the one-line command to run + save to your personal folder:

```powershell
.\scripts\run_and_save_to_personal_folder.ps1 -DestinationFolder "$HOME\Documents\MyPodcastFiles"
```

4. If you only want to save files without running generation:

```powershell
.\scripts\run_and_save_to_personal_folder.ps1 -DestinationFolder "$HOME\Documents\MyPodcastFiles" -SkipRun
```

5. Confirm output paths printed in the terminal (`Project copy:` and `Archive:`).


## Troubleshooting: "script is not recognized" in PowerShell

If you get:
`The term '.\scripts\run_and_save_to_personal_folder.ps1' is not recognized...`

Do these checks in PowerShell:

```powershell
# 1) Confirm your current location
Get-Location

# 2) Go to the repo root (where scripts/ exists)
cd C:\path\to\AI_Podcast

# 3) Confirm script exists
Get-ChildItem .\scripts\run_and_save_to_personal_folder.ps1

# 4) Run it
.\scripts\run_and_save_to_personal_folder.ps1 -DestinationFolder "$HOME\Documents\MyPodcastFiles" -SkipRun
```

If you're already inside `daily_ai_podcast_project`, use the project-local script instead:

```powershell
.\scripts\run_and_save_to_personal_folder.ps1 -DestinationFolder "$HOME\Documents\MyPodcastFiles" -SkipRun
```

(That file now exists under `daily_ai_podcast_project/scripts/` too.)


## If `./scripts/...` does not exist

Based on your error, your checkout likely does **not** have a top-level `scripts/` folder.
Use one of these commands from `C:\path\to\AI_Podcast`:

```powershell
# Option A (new root wrapper - auto-detects script location)
.\run_and_save_to_personal_folder.ps1 -DestinationFolder "$HOME\Documents\MyPodcastFiles" -SkipRun

# Option B (project-local script)
.\daily_ai_podcast_project\scripts\run_and_save_to_personal_folder.ps1 -DestinationFolder "$HOME\Documents\MyPodcastFiles" -SkipRun
```

You can confirm the file exists with:

```powershell
Get-ChildItem .\daily_ai_podcast_project\scripts\run_and_save_to_personal_folder.ps1
```


## PowerShell fallback (no script file required)

If PowerShell says `run_and_save_to_personal_folder.ps1` is not recognized, run these commands directly
(without relying on any `.ps1` file):

```powershell
# Optional: run generation first
cd .\daily_ai_podcast_project
python -m daily_ai_podcast.generate_podcast
cd ..

# Save copy + zip to your personal folder
$destRoot = "$HOME\Documents\MyPodcastFiles"
$src = Join-Path (Get-Location) "daily_ai_podcast_project"
$ts = Get-Date -Format "yyyyMMdd_HHmmss"
$dest = Join-Path $destRoot "daily_ai_podcast_project_$ts"
$zip = Join-Path $destRoot "daily_ai_podcast_project_$ts.zip"

New-Item -ItemType Directory -Force -Path $destRoot | Out-Null
Copy-Item -Path $src -Destination $dest -Recurse -Force
if (Test-Path $zip) { Remove-Item $zip -Force }
Compress-Archive -Path $dest -DestinationPath $zip

Write-Host "Project copy: $dest"
Write-Host "Archive: $zip"
```


## Fix for your exact PowerShell errors

Your errors happened for two reasons:
1. `python -m daily_ai_podcast.generate_podcast` was run where Python couldn't see the package.
2. You ran `cd ..`, so `$src` pointed to a folder that no longer existed at that location.

Use these exact commands and **do not change directories mid-way**:

```powershell
# 0) Set your repo root once
$repoRoot = "C:\path\to\AI_Podcast"

# 1) Verify project folder exists
Get-ChildItem "$repoRoot\daily_ai_podcast_project"

# 2) Run generator from repo root
cd $repoRoot
python -m daily_ai_podcast.generate_podcast

# 3) Save copy + zip using absolute source path
$destRoot = "$HOME\Documents\MyPodcastFiles"
$src = Join-Path $repoRoot "daily_ai_podcast_project"
$ts = Get-Date -Format "yyyyMMdd_HHmmss"
$dest = Join-Path $destRoot "daily_ai_podcast_project_$ts"
$zip = Join-Path $destRoot "daily_ai_podcast_project_$ts.zip"

New-Item -ItemType Directory -Force -Path $destRoot | Out-Null
Copy-Item -Path $src -Destination $dest -Recurse -Force
if (Test-Path $zip) { Remove-Item $zip -Force }
Compress-Archive -Path $dest -DestinationPath $zip

Write-Host "Project copy: $dest"
Write-Host "Archive: $zip"
```

## Where files are saved (exact locations)
- Main project files: `daily_ai_podcast_project/` (inside this repo)
- Pre-grouped copy folder: `PERSONAL_COPY_FOLDER/` (inside this repo)
- Temp export outputs: `temp_drop_exports/` (inside this repo)

Print exact absolute paths:
```bash
./scripts/where_are_my_files.sh
```

## How to navigate to these paths in this environment
From the shell:

```bash
# go to repo root
cd /workspace/AI_Podcast

# list key folders
pwd
ls

# go to project code
cd /workspace/AI_Podcast/daily_ai_podcast_project

# go to exported bundles
cd /workspace/AI_Podcast/temp_drop_exports
```

If you are already in `/workspace/AI_Podcast`, you can use relative paths:

```bash
cd daily_ai_podcast_project
cd ../temp_drop_exports
```

