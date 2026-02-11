@echo off
REM Git Push Script for Audio Transcribe Project

setlocal enabledelayedexpansion

set PROJECT_PATH=C:\Users\gouri\audiotrscribe
set GITHUB_REPO=https://github.com/gourimahapatracode/audio-trascribe.git

echo.
echo ====================================================
echo    Pushing Code to GitHub
echo ====================================================
echo.
echo 📁 Project: %PROJECT_PATH%
echo 🔗 Repository: %GITHUB_REPO%
echo.

cd /d "%PROJECT_PATH%"

REM Check if git is initialized
if not exist ".git" (
    echo 🔧 Initializing Git repository...
    git init
    if !ERRORLEVEL! NEQ 0 (
        echo ❌ Failed to initialize git
        pause
        exit /b 1
    )
    echo ✅ Git repository initialized
    echo.
)

REM Add remote origin
echo 📌 Adding remote origin...
git remote add origin "%GITHUB_REPO%" 2>nul
if !ERRORLEVEL! EQU 0 (
    echo ✅ Remote added
) else (
    echo 📝 Remote already exists, updating...
    git remote set-url origin "%GITHUB_REPO%"
)
echo.

REM Configure git user (if needed)
echo 👤 Configuring git user...
git config user.name "gourimahapatracode" 2>nul
git config user.email "gouri@example.com" 2>nul
echo.

REM Add all files
echo 📦 Adding files to staging area...
git add .
if !ERRORLEVEL! NEQ 0 (
    echo ❌ Failed to add files
    pause
    exit /b 1
)
echo ✅ Files added
echo.

REM Check git status
echo 📊 Git Status:
git status
echo.

REM Commit changes
echo 💬 Creating commit...
git commit -m "Initial commit: Audio transcription project with Whisper integration"
if !ERRORLEVEL! NEQ 0 (
    echo ⚠️  Nothing to commit or commit failed
) else (
    echo ✅ Commit created
)
echo.

REM Push to GitHub
echo 🚀 Pushing to GitHub...
git branch -M main
git push -u origin main
if !ERRORLEVEL! EQU 0 (
    echo ✅ Successfully pushed to GitHub!
    echo.
    echo 🎉 Your code is now on GitHub!
    echo 📍 Repository: %GITHUB_REPO%
) else (
    echo ⚠️  Push may require authentication
    echo.
    echo 📝 If prompted for credentials:
    echo    - Use your GitHub username
    echo    - Use a Personal Access Token as password
    echo      (https://github.com/settings/tokens)
    echo.
    echo 🔄 Try pushing again with:
    echo    git push -u origin main
)

echo.
echo ====================================================
pause
