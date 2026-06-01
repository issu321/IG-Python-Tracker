@echo off
REM ╔══════════════════════════════════════════════════════════════╗
REM ║  IG-Python-Tracker Installer (Windows)                       ║
REM ║  Author: issu321 | https://github.com/issu321               ║
REM ║  Repo: https://github.com/issu321/IG-Python-Tracker       ║
REM ╚══════════════════════════════════════════════════════════════╝

title IG-Python-Tracker Installer
color 0A

echo.
echo  ============================================================
echo   ^|  ^|  IG-Python-Tracker Installer v4.0.0-PRO             ^|
echo   ^|  ^|  Advanced Phone Number OSINT Suite                 ^|
echo   ^|  ^|  By: issu321 ^| github.com/issu321                  ^|
echo  ============================================================
echo.

REM Check Python
echo [+] Checking Python installation...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [!] Python is not installed or not in PATH.
    echo [*] Please install Python 3.8+ from https://python.org
    echo [*] Make sure to check "Add Python to PATH" during installation.
    pause
    exit /b 1
)

for /f "tokens=2" %%a in ('python --version') do set PYVER=%%a
echo [+] Found Python %PYVER%

REM Create virtual environment
if exist "venv" (
    echo [*] Virtual environment already exists.
    set /p RECREATE="[*] Remove and recreate? (y/N): "
    if /I "%RECREATE%"=="y" (
        rmdir /s /q "venv"
        echo [+] Creating fresh virtual environment...
        python -m venv venv
    )
) else (
    echo [+] Creating virtual environment...
    python -m venv venv
)

REM Activate and install
echo [+] Activating virtual environment...
call venv\Scriptsctivate.bat

echo [+] Upgrading pip...
python -m pip install --upgrade pip

echo [+] Installing dependencies...
if exist "requirements.txt" (
    pip install -r requirements.txt
) else (
    echo [!] requirements.txt not found! Installing core packages...
    pip install streamlit phonenumbers pycountry requests beautifulsoup4 lxml Pillow qrcode reportlab pandas folium geopy timezonefinder pytz
)

echo.
echo  ============================================================
echo   ^|  ^|  Installation Complete!                           ^|
echo  ============================================================
echo.
echo [+] To start the application, run:
echo     start.bat
echo.
echo [+] Or manually:
echo     venv\Scriptsctivate.bat
echo     streamlit run app.py
echo.
echo [+] GitHub: https://github.com/issu321/IG-Python-Tracker
echo.
echo  ^|  ETHICAL USE ONLY: For authorized security testing.      ^|
echo.
pause
