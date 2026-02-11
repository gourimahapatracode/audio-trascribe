@echo off
REM Fix GitHub Authentication Error

setlocal enabledelayedexpansion

echo.
echo ====================================================
echo    GitHub Authentication Fix
echo ====================================================
echo.
echo Problem: Logged in as wrong account
echo Solution: Clear credentials and re-authenticate
echo.

set PROJECT_PATH=C:\Users\gouri\audiotrscribe
set GITHUB_REPO=https://github.com/gourimahapatracode/audio-trascribe.git

cd /d "%PROJECT_PATH%"

echo 1️⃣  Clearing old GitHub credentials...
git credential-manager erase https://github.com
if !ERRORLEVEL! EQU 0 (
    echo ✅ Credentials cleared
) else (
    echo ⚠️  Could not clear credentials (might already be cleared)
)
echo.

echo 2️⃣  Verifying repository URL...
git remote -v
echo.

echo 3️⃣  Setting correct remote URL...
git remote set-url origin "%GITHUB_REPO%"
echo ✅ Remote URL set
echo.

echo 4️⃣  Configuring git user...
git config user.name "gourimahapatracode"
git config user.email "gouri@example.com"
echo ✅ User configured as: gourimahapatracode
echo.

echo ====================================================
echo    READY TO PUSH
echo ====================================================
echo.
echo 📌 When prompted for credentials:
echo    Username: gourimahapatracode
echo    Password: Use Personal Access Token
echo.
echo 🔗 Get your token: https://github.com/settings/tokens
echo    (Select 'repo' scope and copy token)
echo.
echo ====================================================
echo.

pause

echo.
echo 🚀 Pushing to GitHub...
git push -u origin main -v

if !ERRORLEVEL! EQU 0 (
    echo.
    echo ✅ SUCCESS! Code pushed to GitHub!
    echo 📍 Repository: %GITHUB_REPO%
) else (
    echo.
    echo ❌ Push failed
    echo 📝 Make sure you used the correct Personal Access Token
    echo 🔗 Generate token: https://github.com/settings/tokens
)

echo.
pause
