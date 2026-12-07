@echo off
cd /d "%~dp0"
python -m pip install -U -r requirements.txt pyinstaller
if errorlevel 1 exit /b 1
python build_exe.py
pause
