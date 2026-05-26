#!/bin/bash
# Quick setup script for NotebookLM Research Agent

echo "🚀 NotebookLM Research Agent - Quick Setup"
echo "==========================================="
echo ""

# Check Python version
python_version=$(python --version 2>&1 | awk '{print $2}')
echo "✅ Python version: $python_version"

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python -m venv venv
fi

# Activate virtual environment
if [ -f "venv/bin/activate" ]; then
    source venv/bin/activate
else
    source venv/Scripts/activate  # Windows
fi

echo "✅ Virtual environment activated"

# Install dependencies
echo "📥 Installing dependencies..."
pip install -e . > /dev/null 2>&1

echo "✅ Dependencies installed"

# Check for .env file
if [ ! -f ".env" ]; then
    echo "⚠️  .env file not found"
    echo "📋 Copy .env.example to .env and add your API keys:"
    echo "   ANTHROPIC_API_KEY=<your-key>"
    echo "   TAVILY_API_KEY=<your-key>"
    echo ""
    exit 1
fi

echo "✅ .env file found"

# Test agent initialization
echo ""
echo "🧪 Testing agent initialization..."
python -c "from agent import initialize_agent; agent = initialize_agent(); print('✅ Agent initialized successfully!')" 2>&1

if [ $? -eq 0 ]; then
    echo ""
    echo "🎉 Setup complete!"
    echo ""
    echo "To start the application, run:"
    echo "   python ui.py"
    echo ""
    echo "Then open: http://localhost:7860"
else
    echo "❌ Agent initialization failed. Check your API keys in .env"
    exit 1
fi
