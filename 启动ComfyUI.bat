@echo off
title ComfyUI
echo ============================================
echo   ComfyUI Launcher
echo ============================================
echo.
echo   http://127.0.0.1:8188
echo   Press Ctrl+C to stop
echo ============================================
echo.

cd /d "%~dp0"
venv\Scripts\python.exe -X utf8 main.py --windows-standalone-build

pause
