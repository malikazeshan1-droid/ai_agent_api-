@echo off
echo ========================================
echo  AI API Testing Agent - Backend Server
echo ========================================
echo.

cd backend

echo Checking Python installation...
python --version
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    pause
    exit /b 1
)

echo.
echo Checking virtual environment...
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)

echo.
echo Activating virtual environment...
call venv\Scripts\activate

echo.
echo Installing dependencies...
pip install -r requirements.txt --quiet

echo.
echo Checking .env file...
if not exist ".env" (
    echo WARNING: .env file not found!
    echo Please copy .env.example to .env and add your GOOGLE_API_KEY
    echo.
    copy .env.example .env
    echo Created .env file. Please edit it and add your Gemini API key.
    echo.
    pause
)

echo.
echo ========================================
echo  Starting Backend Server...
echo ========================================
echo.
python main.py
