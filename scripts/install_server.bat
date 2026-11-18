@echo off
setlocal
cd /d "%~dp0\.."
where py >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo Python 3 is required. Download it from https://www.python.org/downloads/windows/
    exit /b 1
)
if not exist .venv (
    py -3 -m venv .venv
)
call .venv\Scripts\activate.bat
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -c "from server.database import initialize_database; initialize_database(); print('Database created successfully')"

echo.
echo Smart Factory server installation complete.
echo Run start_server.bat to launch the dashboard.
