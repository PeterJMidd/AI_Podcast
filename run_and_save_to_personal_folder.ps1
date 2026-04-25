param(
    [Parameter(Mandatory = $true)]
    [string]$DestinationFolder,

    [switch]$SkipRun
)

$ErrorActionPreference = 'Stop'

$RepoRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$RootScript = Join-Path $RepoRoot 'scripts/run_and_save_to_personal_folder.ps1'
$ProjectScript = Join-Path $RepoRoot 'daily_ai_podcast_project/scripts/run_and_save_to_personal_folder.ps1'

if (Test-Path $RootScript) {
    & $RootScript -DestinationFolder $DestinationFolder -SkipRun:$SkipRun
    exit 0
}

if (Test-Path $ProjectScript) {
    & $ProjectScript -DestinationFolder $DestinationFolder -SkipRun:$SkipRun
    exit 0
}

Write-Error "Could not find run-and-save script in either: $RootScript or $ProjectScript"
exit 1
