@echo off
setlocal
cd /d "%~dp0prototype"
echo Open http://localhost:8765/ in your browser.
echo Keep this window open. Press Ctrl+C to stop.
"%~dp0.venv\Scripts\python.exe" -m app.server
if errorlevel 1 pause
