@echo off
title Install Auto-Retry for Antigravity
cd /d "%~dp0"
echo.
echo   This will inject the auto-retry script into Antigravity.
echo   Close Antigravity first!
echo.
pause
python install.py
pause
