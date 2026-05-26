@echo off
REM Quick setup script for NotebookLM Research Agent (Windows)

echo.
echo 🚀 NotebookLM Research Agent - Quick Setup
echo ===========================================
echo.

REM Check Python version
python --version
if %errorlevel% neq 0 (
    echo ❌ Python not found. Please install Python 3.10+
    exit /b 1
)
echo ✅ Python found

REM Create virtual environment if it doesn't exist
if not exist "venv" (
    echo 📦 Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
echo ✅ Virtual environment created
call venv\Scripts\activate.bat

REM Install dependencies
echo 📥 Installing dependencies...
pip install -e . > nul 2>&1

if %errorlevel% neq 0 (
    echo ❌ Failed to install dependencies
    exit /b 1
)
echo ✅ Dependencies installed

REM Check for .env file
if not exist ".env" (
    echo ⚠️  .env file not found
    echo 📋 Copy .env.example to .env and add your API keys:
    echo    ANTHROPIC_API_KEY=^<your-key^>
    echo    TAVILY_API_KEY=^<your-key^>
    echo.
    exit /b 1
)
echo ✅ .env file found

REM Test agent initialization
echo.
echo 🧪 Testing agent initialization...
python -c "from agent import initialize_agent; agent = initialize_agent(); print('✅ Agent initialized successfully!')"

if %errorlevel% neq 0 (
    echo ❌ Agent initialization failed. Check your API keys in .env
    exit /b 1
)

echo.
echo 🎉 Setup complete!
echo.
echo To start the application, run:
echo    python ui.py
echo.
echo Then open: http://localhost:7860
echo.
pause
