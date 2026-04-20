@echo off
title Uninstall Auto-Retry for Antigravity
cd /d "%~dp0"
echo.
echo   This will remove the auto-retry script from Antigravity.
echo   Close Antigravity first!
echo.
pause
python install.py --uninstall
pause
