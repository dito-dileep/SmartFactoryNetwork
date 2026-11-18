@echo off
setlocal
cd /d "%~dp0\.."
if not exist .venv\Scripts\python.exe (
    echo Missing virtual environment. Run install_client.bat first.
    exit /b 1
)
call .venv\Scripts\activate.bat
python simulator\industrial_simulator.py --server http://127.0.0.1:5000 --interval 10
