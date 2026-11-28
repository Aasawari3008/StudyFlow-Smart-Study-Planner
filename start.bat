@echo off
cd /d "%~dp0"

py -m pip show flask >nul 2>&1
if errorlevel 1 (
    py -m pip install -r requirements.txt
)

start "" "http://127.0.0.1:5000"
py app.py
pause
