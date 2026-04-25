param(
    [Parameter(Mandatory = $true)]
    [string]$DestinationFolder,

    [switch]$SkipRun
)

$ErrorActionPreference = 'Stop'

$RepoRoot = Split-Path -Parent $PSScriptRoot
$ProjectDir = Join-Path $RepoRoot 'daily_ai_podcast_project'
$Timestamp = Get-Date -Format 'yyyyMMdd_HHmmss'
$ExportDir = Join-Path $DestinationFolder "daily_ai_podcast_project_$Timestamp"
$ArchivePath = Join-Path $DestinationFolder "daily_ai_podcast_project_$Timestamp.zip"

if (-not $SkipRun) {
    Write-Host 'Running pipeline first (requires .env + API credentials)...'
    Push-Location $ProjectDir
    try {
        python -m daily_ai_podcast.generate_podcast
    }
    finally {
        Pop-Location
    }
}
else {
    Write-Host 'Skipping pipeline run.'
}

New-Item -ItemType Directory -Force -Path $DestinationFolder | Out-Null
Copy-Item -Path $ProjectDir -Destination $ExportDir -Recurse -Force

if (Test-Path $ArchivePath) {
    Remove-Item $ArchivePath -Force
}
Compress-Archive -Path $ExportDir -DestinationPath $ArchivePath

Write-Host 'Done.'
Write-Host "Project copy: $ExportDir"
Write-Host "Archive: $ArchivePath"
