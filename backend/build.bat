@echo off
echo ========================================
echo Building SYNTRIX SOC Engine Executable
echo ========================================

echo.
echo [1/4] Building Frontend...
cd ..\frontend
call npm run build
if errorlevel 1 (
    echo Frontend build failed!
    pause
    exit /b 1
)

echo.
echo [2/4] Installing PyInstaller...
cd ..\backend
pip install pyinstaller

echo.
echo [3/4] Building Executable (this may take 2-3 minutes)...
pyinstaller syntrix.spec --clean

echo.
echo ========================================
echo BUILD COMPLETE!
echo ========================================
echo.
echo Executable created at:
echo   backend\dist\syntrix-soc-engine.exe
echo.
echo File size: ~50-80 MB
echo.
echo To run: Double-click the .exe file
echo Browser will auto-open to http://localhost:8000
echo.
pause
