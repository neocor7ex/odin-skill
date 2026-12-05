# Install or update odin-skill in a project (Windows PowerShell).
#   powershell -ExecutionPolicy Bypass -File install.ps1 -Project "C:\path\project" [-Source <git url or path>]
# Source default: $env:ODIN_SRC, else the public GitHub repo.
#   e.g. "https://github.com/neocor7ex/odin-skill.git", "C:\src\odin-skill", "user@host:/path/to/odin-skill"
# Run again later to update (git pull). Needs Git for Windows.
param(
  [Parameter(Mandatory = $true)][string]$Project,
  [string]$Source = $(if ($env:ODIN_SRC) { $env:ODIN_SRC } else { "https://github.com/neocor7ex/odin-skill.git" })
)
$ErrorActionPreference = "Stop"

if (-not (Test-Path -LiteralPath $Project -PathType Container)) { throw "Project folder not found: $Project" }
$Skills = Join-Path $Project ".claude\skills"
$Dest = Join-Path $Skills "odin-skill"

if (Test-Path -LiteralPath (Join-Path $Dest ".git")) {
  Write-Host "Updating $Dest"
  git -C "$Dest" pull --ff-only
} elseif (Test-Path -LiteralPath $Dest) {
  throw "$Dest exists but is not a git clone. Rename or remove it, then run again."
} else {
  New-Item -ItemType Directory -Force -Path $Skills | Out-Null
  Write-Host "Cloning $Source -> $Dest"
  git clone "$Source" "$Dest"
}
if ($LASTEXITCODE -ne 0) { throw "git failed (exit $LASTEXITCODE)" }
if (-not (Test-Path -LiteralPath (Join-Path $Dest "SKILL.md"))) { throw "SKILL.md missing in $Dest" }
Write-Host "OK: odin-skill installed. Restart Claude in the project to load it."
