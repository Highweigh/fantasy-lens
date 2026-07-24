@echo off
setlocal
set "FANTASY_LENS_BOT_DIR=%~dp0"
powershell.exe -NoExit -ExecutionPolicy Bypass -Command "Set-Location -LiteralPath $env:FANTASY_LENS_BOT_DIR; Write-Host 'Starting Fantasy Lens Discord bot...' -ForegroundColor Cyan; & '.\.venv\Scripts\python.exe' -m fantasy_lens_bot"
