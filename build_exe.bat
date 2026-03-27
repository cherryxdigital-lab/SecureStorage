@echo off
cd /d "%~dp0"
REM Script to build standalone executable using PyInstaller
echo Building Secure Storage executable...

where python > nul 2>&1
if errorlevel 1 (
    echo Python not found in PATH.
    pause
    exit /b 1
)

echo Installing build dependencies...
python -m pip install -r requirements-build.txt
if errorlevel 1 (
    echo Dependency installation failed!
    pause
    exit /b 1
)

REM Build the executable
echo.
echo Creating standalone executable...
python -m PyInstaller --clean "Secure Storage Pro.spec"

if errorlevel 1 (
    echo Build failed!
    pause
    exit /b 1
)

echo.
echo Build completed successfully!
echo Executable is located in: dist\Secure Storage Pro.exe
echo.
pause
