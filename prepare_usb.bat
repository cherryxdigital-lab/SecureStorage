@echo off
echo Secure Storage Pro - Portable Build Setup
echo ==========================================
echo.
echo This script will prepare your project for USB distribution
echo.

REM Check Python installation
python --version > nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH!
    echo Please install Python 3.8 or higher from python.org
    pause
    exit /b 1
)

echo [1/3] Installing required packages...
python -m pip install --upgrade pyinstaller cryptography tkinterdnd2 > nul 2>&1

echo [2/3] Building executable (this may take 1-2 minutes)...
if exist dist (
    rmdir /s /q dist > nul 2>&1
)
if exist build (
    rmdir /s /q build > nul 2>&1
)

pyinstaller --onefile --windowed --name="Secure Storage Pro" ^
    --add-data "config.json;." ^
    --add-data "data.enc;." ^
    --distpath=dist ^
    main.py > build.log 2>&1

if errorlevel 1 (
    echo ERROR: Build failed! Check build.log for details
    pause
    exit /b 1
)

echo [3/3] Preparing USB files...
if not exist "USB_Build" mkdir USB_Build

xcopy /Y "dist\Secure Storage Pro.exe" "USB_Build\" > nul 2>&1
xcopy /Y "config.json" "USB_Build\" > nul 2>&1
xcopy /Y "data.enc" "USB_Build\" > nul 2>&1
xcopy /Y "autorun.inf" "USB_Build\" > nul 2>&1
xcopy /Y "start.bat" "USB_Build\" > nul 2>&1
xcopy /Y "README.md" "USB_Build\" > nul 2>&1

echo.
echo =========================================
echo BUILD COMPLETED SUCCESSFULLY!
echo =========================================
echo.
echo To use on USB drive:
echo 1. Copy all files from USB_Build\ folder to your USB drive root
echo 2. Insert USB drive on any Windows PC (no Python needed)
echo 3. Run "Secure Storage Pro.exe" or auto-launch will start
echo.
echo Files ready in: USB_Build\
echo.
pause
