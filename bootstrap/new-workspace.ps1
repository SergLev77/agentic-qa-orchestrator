# Creates the execution layer (layer B) for the Agentic QA Orchestrator.
# Copies starter templates without overwriting existing files.
#
# Usage:
#   pwsh bootstrap/new-workspace.ps1 -Target "$HOME/Documents/qa-project"

param(
    [string]$Target = (Join-Path $HOME "Documents/qa-project")
)

$ErrorActionPreference = "Stop"

$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$templates = Join-Path $scriptDir "templates"

if (-not (Test-Path $templates)) {
    Write-Error "Templates folder not found: $templates"
    exit 1
}

$dirs = @(
    "core",
    "knowledge/domain",
    "knowledge/integrations",
    "knowledge/qa",
    "features",
    "scripts",
    "tools",
    ".secrets"
)

Write-Host "Creating workspace at $Target"
foreach ($d in $dirs) {
    $path = Join-Path $Target $d
    New-Item -ItemType Directory -Force -Path $path | Out-Null
}

# Copy templates, never overwrite.
Get-ChildItem -Path $templates -Recurse -File | ForEach-Object {
    $rel = $_.FullName.Substring($templates.Length).TrimStart('\', '/')
    $dest = Join-Path $Target $rel
    $destDir = Split-Path -Parent $dest
    if (-not (Test-Path $destDir)) {
        New-Item -ItemType Directory -Force -Path $destDir | Out-Null
    }
    if (Test-Path $dest) {
        Write-Host "  skip (exists): $rel"
    } else {
        Copy-Item $_.FullName $dest
        Write-Host "  create: $rel"
    }
}

Write-Host ""
Write-Host "Done. Next steps:"
Write-Host "  1. Edit core/STANDS.md and core/knowledge-index.md with your real stands and routes."
Write-Host "  2. Put real scripts into scripts/ (names must match AGENTS.md and the skills)."
Write-Host "  3. Put tokens into env / .secrets/ / .env (never into tracked files)."
Write-Host "  4. Run the 'agent-onboarding' skill, then 'access-verify'."
Write-Host "  5. Confirm the first real fact (SQL row, log, fetched test case)."
