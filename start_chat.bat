@echo off
setlocal
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
  echo First-time setup...
  call setup_windows.bat
  if errorlevel 1 exit /b 1
)
call ".venv\Scripts\activate.bat"
python chat_app.py
if errorlevel 1 pause
