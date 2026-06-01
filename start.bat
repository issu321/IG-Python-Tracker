@echo off
REM IG-Python-Tracker Launcher (Windows)
REM Author: issu321 | https://github.com/issu321

title IG-Python-Tracker
color 0A

echo.
echo  ^|  ^|  Starting IG-Python-Tracker...                    ^|
echo  ^|  ^|  By: issu321 ^| github.com/issu321                  ^|
echo.

if not exist "venv" (
    echo [!] Virtual environment not found. Run install.bat first.
    pause
    exit /b 1
)

call venv\Scriptsctivate.bat

where streamlit >nul 2>&1
if %errorlevel% neq 0 (
    echo [!] Streamlit not found. Installing...
    pip install streamlit
)

echo [+] Launching Streamlit...
streamlit run app.py %*
