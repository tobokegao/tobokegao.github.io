# The daily X update (decision 0030), run once a day by Windows Task Scheduler:
#   powershell -NoProfile -ExecutionPolicy Bypass -File scripts\x_daily.ps1
# It starts Claude Code without a window, with Chrome, and lets it use only the tools the
# routine in scripts/x_daily_prompt.md needs. The log and the report go to work/x/daily/.
$ErrorActionPreference = "Stop"
# claude writes UTF-8; without this PowerShell 5 reads it as cp932 and the log is garbled
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$OutputEncoding = New-Object System.Text.UTF8Encoding $false
$root = Split-Path -Parent $PSScriptRoot
Set-Location $root
$env:PYTHONUTF8 = "1"
# With ANTHROPIC_API_KEY set, Claude Code runs on the API key and bills it instead of the
# Max plan (CLAUDE.md, decision 0045). Drop it for this run, whatever the machine has.
Remove-Item Env:ANTHROPIC_API_KEY -ErrorAction SilentlyContinue
# Do not use the long-lived sign-in from `claude setup-token` (~/.claude-oauth-token) here:
# with CLAUDE_CODE_OAUTH_TOKEN set, the Claude in Chrome tools are not offered at all, and
# every run from 2026-12-13 stopped with "could not reach Chrome" (tested 2026-12-16:
# ToolSearch finds mcp__claude-in-chrome__* without the token, not with it).
# Use the normal sign-in, and drop the variable in case the machine sets it.
Remove-Item Env:CLAUDE_CODE_OAUTH_TOKEN -ErrorAction SilentlyContinue
$start = Get-Date
$day = Get-Date -Format "yyyy-MM-dd"
$dir = Join-Path $root "work\x\daily"
New-Item -ItemType Directory -Force -Path $dir | Out-Null

$allowed = @(
  "Read", "Edit(work/x/**)", "ToolSearch",
  "mcp__claude-in-chrome__tabs_context_mcp", "mcp__claude-in-chrome__tabs_create_mcp",
  "mcp__claude-in-chrome__tabs_close_mcp", "mcp__claude-in-chrome__navigate",
  "mcp__claude-in-chrome__javascript_tool", "mcp__claude-in-chrome__browser_batch",
  "mcp__claude-in-chrome__computer",
  "Bash(git branch --show-current)", "Bash(git status:*)", "Bash(git add data/memo)",
  "Bash(git commit data/memo:*)", "Bash(git push origin renewal)",
  "Bash(python scripts/x_daily.py:*)", "Bash(python scripts/check.py --all)"
)
$prompt = Get-Content -Raw -Encoding UTF8 (Join-Path $PSScriptRoot "x_daily_prompt.md")
# claude writes notices to stderr; with "Stop" PowerShell 5 would treat them as a failure
$ErrorActionPreference = "Continue"
# Out-File: a plain *> would write the log in UTF-16 (PowerShell 5)
# The routine goes in through the pipe: as an argument, PowerShell 5 cuts it at the first " in it
$prompt | claude -p --chrome --allowedTools $allowed 2>&1 | Out-File -Encoding utf8 (Join-Path $dir "$day.log")

# The task ends with 0 even when the routine stopped halfway (2026-12-22 to 26 went unnoticed
# for five days). It worked when merge finished, and either found nothing new or its commit of
# data/memo is on origin's renewal. Otherwise tell the phone.
$merged = Join-Path $dir "merged.txt"
$worked = $false
if ((Test-Path $merged) -and (Get-Item $merged).LastWriteTime -gt $start) {
  $new = (Get-Content -Raw $merged).Trim()
  $worked = ($new -eq "0") -or [bool](git log origin/renewal --since="$($start.ToString('o'))" --format=%h -- data/memo)
}
if (-not $worked) {
  & (Join-Path $PSScriptRoot "x_daily_notify.ps1") -Day $day 2>&1 | Out-File -Encoding utf8 (Join-Path $dir "$day-notify.log")
}
