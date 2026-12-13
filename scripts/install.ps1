# Install or update odin-skill in a project (Windows PowerShell), for one or more coding agents.
#   powershell -ExecutionPolicy Bypass -File install.ps1 -Project "C:\path\project" [-Source <git url or path>] [-Agents claude,antigravity]
# Agents: claude (.claude\skills), antigravity (.agents\skills), opencode (.opencode\skills), hermes (%USERPROFILE%\.hermes\skills).
# Default agents: claude,antigravity (OpenCode reads both). One real clone is kept; the other places get junction links to it.
# Source default: $env:ODIN_SRC, else the public GitHub repo.
#   e.g. "https://github.com/neocor7ex/odin-skill.git", "C:\src\odin-skill", "user@host:/path/to/odin-skill"
# Run again later to update (git pull). Needs Git for Windows.
param(
  [Parameter(Mandatory = $true)][string]$Project,
  [string]$Source = $(if ($env:ODIN_SRC) { $env:ODIN_SRC } else { "https://github.com/neocor7ex/odin-skill.git" }),
  [string[]]$Agents = $(if ($env:ODIN_AGENTS) { $env:ODIN_AGENTS -split "," } else { @("claude", "antigravity") })
)
$ErrorActionPreference = "Stop"

if (-not (Test-Path -LiteralPath $Project -PathType Container)) { throw "Project folder not found: $Project" }
$Project = (Resolve-Path -LiteralPath $Project).Path
$Map = @{ claude = ".claude\skills"; antigravity = ".agents\skills"; opencode = ".opencode\skills" }
foreach ($a in $Agents) { if (-not ($Map.ContainsKey($a) -or $a -eq "hermes")) { throw "Unknown agent '$a' (use claude, antigravity, opencode, hermes)" } }

$Canon = $null
foreach ($d in $Map.Values) { if (Test-Path -LiteralPath (Join-Path $Project "$d\odin-skill\.git")) { $Canon = $d; break } }
if (-not $Canon) { foreach ($a in $Agents) { if ($Map.ContainsKey($a)) { $Canon = $Map[$a]; break } } }
if (-not $Canon) { throw "List at least one project-level agent (claude, antigravity or opencode)." }
$Dest = Join-Path $Project "$Canon\odin-skill"

if (Test-Path -LiteralPath (Join-Path $Dest ".git")) {
  Write-Host "Updating $Dest"
  git -C "$Dest" pull --ff-only
} elseif (Test-Path -LiteralPath $Dest) {
  throw "$Dest exists but is not a git clone. Rename or remove it, then run again."
} else {
  New-Item -ItemType Directory -Force -Path (Join-Path $Project $Canon) | Out-Null
  Write-Host "Cloning $Source -> $Dest"
  git clone "$Source" "$Dest"
}
if ($LASTEXITCODE -ne 0) { throw "git failed (exit $LASTEXITCODE)" }
if (-not (Test-Path -LiteralPath (Join-Path $Dest "SKILL.md"))) { throw "SKILL.md missing in $Dest" }

foreach ($a in $Agents) {
  if ($a -eq "hermes") {
    $homeDir = if ($env:HERMES_HOME) { $env:HERMES_HOME } else { Join-Path $env:USERPROFILE ".hermes" }
    $parent = Join-Path $homeDir "skills"
  } elseif ($Map[$a] -eq $Canon) { continue } else { $parent = Join-Path $Project $Map[$a] }
  New-Item -ItemType Directory -Force -Path $parent | Out-Null
  $link = Join-Path $parent "odin-skill"
  if (-not (Test-Path -LiteralPath $link)) {
    New-Item -ItemType Junction -Path $link -Target $Dest | Out-Null
    Write-Host "Linked $link"
  } elseif ((Get-Item -LiteralPath $link).LinkType) {
    Write-Host "Already linked $link"
  } else {
    Write-Warning "Skipped $link: it exists and is not a link"
  }
}
Write-Host "OK: odin-skill installed for: $($Agents -join ', '). Restart the agent in the project to load it."
