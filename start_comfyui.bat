@echo off
chcp 65001 >nul
echo ========================================
echo   ComfyUI 一键启动
echo ========================================
echo.
echo 正在启动 ComfyUI...
echo 启动后请打开浏览器访问: http://127.0.0.1:8188
echo 关闭此窗口即可停止 ComfyUI
echo.
cd /d D:\AI_Program\SD\ComfyUI
venv\Scripts\python.exe main.py --windows-standalone-build
pause
