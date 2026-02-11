@echo off
REM Virtual Environment Setup Script for Windows

echo.
echo ====================================================
echo    Audio Transcribe - Virtual Environment Setup
echo ====================================================
echo.

set VENV_PATH=C:\Users\gouri\audiotrscribe\venv
set PROJECT_PATH=C:\Users\gouri\audiotrscribe

echo 🔧 Creating virtual environment at:
echo    %VENV_PATH%
echo.

REM Create virtual environment
python -m venv "%VENV_PATH%"

if %ERRORLEVEL% EQU 0 (
    echo ✅ Virtual environment created successfully!
    echo.
    echo ====================================================
    echo    ACTIVATION INSTRUCTIONS
    echo ====================================================
    echo.
    echo Run one of these commands to activate:
    echo.
    echo 1️⃣  Command Prompt (CMD):
    echo    %VENV_PATH%\Scripts\activate.bat
    echo.
    echo 2️⃣  PowerShell:
    echo    %VENV_PATH%\Scripts\Activate.ps1
    echo.
    echo 3️⃣  Git Bash:
    echo    source %VENV_PATH%/Scripts/activate
    echo.
    echo ====================================================
    echo.
    echo 📦 After activation, install requirements:
    echo    pip install -r requirements.txt
    echo.
    echo ====================================================
) else (
    echo ❌ Failed to create virtual environment
    pause
    exit /b 1
)

pause
