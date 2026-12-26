# Tell the phone that the daily X update stopped (decision 0030). x_daily.ps1 runs it on such
# a day only; to try it by hand:
#   powershell -NoProfile -ExecutionPolicy Bypass -File scripts\x_daily_notify.ps1
# A "claude -p" run has no Remote Control, so its notification never reaches the phone; a
# "claude --bg" session has it. So a small one is started just to send the notification.
# The message is in x_daily_notify.md (PowerShell 5 would read Japanese in this file as cp932).
# Keep double quotes out of that file: PowerShell 5 cuts an argument at them.
param([string]$Day = (Get-Date -Format "yyyy-MM-dd"))
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
Set-Location (Split-Path -Parent $PSScriptRoot)
Remove-Item Env:ANTHROPIC_API_KEY -ErrorAction SilentlyContinue
Remove-Item Env:CLAUDE_CODE_OAUTH_TOKEN -ErrorAction SilentlyContinue
$text = (Get-Content -Raw -Encoding UTF8 (Join-Path $PSScriptRoot "x_daily_notify.md")).Replace("{DAY}", $Day).Trim()
$out = claude --bg --model haiku --allowedTools ToolSearch PushNotification --name "x-daily-alert-$Day" $text 2>&1 | Out-String
$out
$id = [regex]::Match($out, 'backgrounded\W+([0-9a-f]{6,})').Groups[1].Value
if (-not $id) { "could not start the notification session"; exit 1 }
# sending takes a few seconds; give it a minute and a half, keep its last screen, stop it
Start-Sleep -Seconds 90
$esc = [char]27
((claude logs $id 2>&1 | Out-String) -replace "$esc\[[0-9;?]*[A-Za-z]", '')
claude stop $id 2>&1 | Out-String
