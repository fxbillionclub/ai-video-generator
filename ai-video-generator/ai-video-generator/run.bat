@echo off
title AI Video Generator - Launcher
color 0B
mode con cols=100

echo.
echo  ========================================================================
echo  ========================================================================
echo.
echo                    🎬 AI VIDEO GENERATOR - UNLIMITED EDITION 🎬
echo.
echo                              Desktop Application
echo.
echo  ========================================================================
echo  ========================================================================
echo.

REM Check Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo  ❌ ERROR: Python not found!
    echo.
    echo  Please install Python 3.8 or higher:
    echo  https://www.python.org/downloads/
    echo.
    pause
    exit /b 1
)

echo  ✅ Python found: 
python --version
echo.

REM Check pip
pip --version >nul 2>&1
if %errorlevel% neq 0 (
    echo  ⚠️  pip not found, installing...
    python -m ensurepip --upgrade
)

REM Install dependencies
echo.
echo  📦 Installing dependencies...
pip install -q customtkinter Pillow moviepy gTTS pygame requests numpy 2>nul

if %errorlevel% equ 0 (
    echo  ✅ Dependencies installed successfully
) else (
    echo  ⚠️  Some packages may need manual installation
    echo  Run: pip install -r requirements.txt
)

REM Check FFmpeg
echo.
echo  🔍 Checking FFmpeg...
ffmpeg -version >nul 2>&1
if %errorlevel% neq 0 (
    echo  ⚠️  FFmpeg not found!
    echo.
    echo  Please install FFmpeg:
    echo  - Download from: https://ffmpeg.org/download.html
    echo  - Or run: winget install ffmpeg
    echo.
)

REM Create directories
echo  📁 Creating directories...
if not exist "src" mkdir src
if not exist "output" mkdir output
if not exist "projects" mkdir projects
if not exist "exports" mkdir exports
if not exist "temp" mkdir temp
if not exist "cache" mkdir cache
echo  ✅ Directories ready

REM Main Menu
echo.
echo  ========================================================================
echo   SELECT VERSION TO RUN:
echo  ========================================================================
echo.
echo   [1] 🎬 Full Version (All Features)
echo   [2] 🎬 Demo Version (Lightweight)
echo   [3] ⚙️  Setup/Install Dependencies Only
echo   [4] ❌ Exit
echo.
echo  ========================================================================
echo.

set /p choice="Enter your choice (1/2/3/4): "

if "%choice%"=="1" goto full
if "%choice%"=="2" goto demo
if "%choice%"=="3" goto setup
if "%choice%"=="4" goto exit

:full
echo.
echo  🚀 Starting Full Version...
cd /d "%~dp0src" 2>nul || cd src
python video_agent_full.py
goto end

:demo
echo.
echo  🚀 Starting Demo Version...
cd /d "%~dp0src" 2>nul || cd src
python video_agent_demo.py
goto end

:setup
echo.
echo  ⚙️  Installing dependencies...
pip install -r requirements.txt
echo.
echo  ✅ Setup complete!
echo  Now run the application with run.bat
pause
goto end

:exit
echo.
echo  Goodbye! 👋
exit /b 0

:end
echo.
echo  ========================================================================
echo   Thank you for using AI Video Generator!
echo  ========================================================================
echo.
pause
