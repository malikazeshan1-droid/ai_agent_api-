@echo off
echo ========================================
echo  AI API Testing Agent - Frontend
echo ========================================
echo.

echo Checking Node.js installation...
node --version
if errorlevel 1 (
    echo ERROR: Node.js is not installed or not in PATH
    pause
    exit /b 1
)

echo.
echo Checking dependencies...
if not exist "node_modules" (
    echo Installing dependencies...
    call npm install
)

echo.
echo ========================================
echo  Starting Frontend Development Server...
echo ========================================
echo.
call npm run dev
