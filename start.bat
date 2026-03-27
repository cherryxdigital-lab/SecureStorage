@echo off
REM Auto-launch script for USB drive
cd /d "%~dp0"
if exist "dist\Secure Storage Pro.exe" (
    start "" "dist\Secure Storage Pro.exe"
) else if exist "Secure Storage Pro.exe" (
    start "" "Secure Storage Pro.exe"
) else (
    echo.
    echo Error: Executable not found!
    echo Please run build_exe.bat first
    echo.
    pause
)
