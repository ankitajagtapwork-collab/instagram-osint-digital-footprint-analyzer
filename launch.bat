@echo off
title Instagram OSINT Analyzer
cd /d "%~dp0"

if exist "venv\Scripts\python.exe" (
    "venv\Scripts\python.exe" main.py
) else (
    "%LOCALAPPDATA%\Python\pythoncore-3.15-64\python.exe" main.py
)

pause
