@echo off
setlocal
cd /d "%~dp0\.."
if not exist .venv\Scripts\python.exe (
    echo Missing virtual environment. Run install_client.bat first.
    exit /b 1
)
call .venv\Scripts\activate.bat
python clients\it_client\it_client.py
