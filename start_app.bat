@echo off
echo Fingerprint Time Tracker - Enhanced Edition
echo ===========================================
echo.
echo Choose an option:
echo 1. Run full application (requires fingerprint sensor)
echo 2. Test UI only (no fingerprint required)
echo 3. Install dependencies
echo.
set /p choice="Enter your choice (1-3): "

if "%choice%"=="1" (
    echo.
    echo Starting full application...
    python main.pyw
) else if "%choice%"=="2" (
    echo.
    echo Starting UI test...
    python test_app.py
) else if "%choice%"=="3" (
    echo.
    echo Installing dependencies...
    pip install -r requirements.txt
    echo.
    echo Dependencies installed! You can now run the application.
) else (
    echo Invalid choice. Please run the script again.
)

pause
