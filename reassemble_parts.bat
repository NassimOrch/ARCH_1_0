@echo off
setlocal
cd /d "%~dp0"
if "%~1"=="" (
  echo Usage: reassemble_parts.bat ARCH_1_0_MODEL.zip.parts.json
  pause
  exit /b 1
)
if not exist ".venv\Scripts\python.exe" (
  echo Python must be installed. Run setup_windows.bat first.
  pause
  exit /b 1
)
call ".venv\Scripts\activate.bat"
python scripts\reassemble_release.py "%~1"
if errorlevel 1 pause
