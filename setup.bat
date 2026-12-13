@echo off
title Instagram OSINT Analyzer Setup
cd /d "%~dp0"

echo Installing dependencies...
if not exist "venv\Scripts\python.exe" py -m venv venv

"venv\Scripts\python.exe" -m pip install -r requirements.txt

if errorlevel 1 (
    echo Installation failed.
    pause
    exit /b 1
)

echo Setup complete.
"venv\Scripts\python.exe" main.py
pause
