# 🚀 Getting Started Guide

**Estimated setup time: 5-10 minutes**

## Step 1: Get Your API Keys

### Anthropic API Key (for Claude)
1. Visit https://console.anthropic.com
2. Sign up or log in
3. Go to "API Keys" section
4. Create a new API key
5. Copy the key (starts with `sk-ant-`)

### Tavily API Key (for Search)
1. Visit https://tavily.com
2. Sign up (free tier available)
3. Go to your dashboard
4. Copy your API key

## Step 2: Set Up Environment

### On Windows (PowerShell or Command Prompt)

```bash
# 1. Navigate to project directory
cd "c:\Users\This User\Desktop\AI LangChain"

# 2. Run the setup script
setup.bat

# This will:
# - Create a Python virtual environment
# - Install all dependencies
# - Test the agent initialization
```

### On macOS/Linux

```bash
# 1. Navigate to project directory
cd ~/Desktop/AI\ LangChain

# 2. Run the setup script
bash setup.sh

# Or manually:
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -e .
```

### Manual Setup (All Platforms)

```bash
# Create virtual environment
python -m venv venv

# Activate it
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
# Or with pyproject.toml:
pip install -e .
```

## Step 3: Configure API Keys

**IMPORTANT: Never commit `.env` to git!**

```bash
# Copy the example file
cp .env.example .env

# Edit .env with your text editor and add:
ANTHROPIC_API_KEY=your-key-from-step-1
TAVILY_API_KEY=your-key-from-step-2

# Optional: Change the model if you prefer GPT-4
LLM_MODEL=gpt-4  # or claude-3-opus-20240229
```

## Step 4: Run the Application

```bash
# Make sure virtual environment is activated
# Windows: venv\Scripts\activate
# macOS/Linux: source venv/bin/activate

# Start the Gradio UI
python ui.py
```

Expected output:
```
🚀 Starting NotebookLM-like Research Agent UI...
🌐 Open your browser to http://localhost:7860
Running on local URL:  http://0.0.0.0:7860
```

## Step 5: Open in Browser

Click the link or open: **http://localhost:7860**

You should see the NotebookLM-like Research Agent interface!

## Test the Agent

### First Research Example

1. **Enter a topic:** `"What is quantum computing?"`
2. **Click:** 🚀 Start Research
3. **Wait** for the agent to search (30-60 seconds)
4. **Review** the sources found
5. **Approve** sources you want to use
6. **Get** the summary!

### Other Good Topics to Try

- "Latest AI breakthroughs 2024"
- "How does photosynthesis work"
- "Climate change impacts on weather patterns"
- "History of the internet"
- "Neural networks explained"

## Troubleshooting

### ❌ "ModuleNotFoundError: No module named 'langchain'"

**Solution:** Make sure virtual environment is activated
```bash
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate
```

### ❌ "ANTHROPIC_API_KEY not found"

**Solution:** 
1. Check `.env` exists in project directory
2. Verify API key is not blank
3. Restart the application

```bash
# Check .env exists
cat .env  # Windows: type .env

# Should show:
# ANTHROPIC_API_KEY=sk-ant-xxxxx
# TAVILY_API_KEY=tvly-xxxxx
```

### ❌ "Tavily API Error: Invalid API key"

**Solution:** 
1. Get free key from https://tavily.com
2. Update TAVILY_API_KEY in `.env`
3. Restart application

### ❌ "Port 7860 already in use"

**Solution:** Change port in `ui.py`
```python
# Line around 280
interface.launch(
    server_port=7861  # Change to different port
)
```

Then run: `python ui.py`

### ❌ "Network error" or "Connection timeout"

**Solution:** 
- Check internet connection
- Verify API keys are valid
- Try a different search topic
- Wait a moment and retry

## Next Steps

### Understanding the Code

1. **agent.py** — Core agent logic
2. **session.py** — State management
3. **ui.py** — Gradio interface

Check out the README.md for detailed architecture explanation.

### Run Tests

```bash
# Install dev dependencies
pip install pytest pytest-asyncio

# Run tests
pytest test_agent.py -v
```

### Customize the Agent

Edit `agent.py` to change:
- System prompt (agent's behavior)
- Search parameters (how many results, depth)
- LLM model
- Response format

## Deployment (Optional)

### Local Network Access

Allow other computers to access your instance:

```python
# In ui.py, change:
interface.launch(
    server_name="0.0.0.0",  # Allow external ctions
    server_port=7860,
    share=False
)
```

Then access from another computer:
```
http://your-computer-ip:7860
```

### Public Deployment

(Future: Heroku, Render, AWS, etc.)

## Getting Help

- **LangChain Docs:** https://python.langchain.com
- **Tavily Docs:** https://tavily.com/docs
- **Gradio Docs:** https://www.gradio.app/guides
- **GitHub Issues:** (Create an issue in the repo)

## What to Do Next

1. ✅ Run the setup
2. ✅ Add your API keys
3. ✅ Start the application
4. ✅ Try some research topics
5. ✅ Explore the code
6. ✅ Customize the agent
7. ✅ Deploy it!

---

**Now you're ready! 🎉**

The project is fully set up and ready to use. Start researching topics autonomously!

Any issues? Check the Troubleshooting section above or review README.md for more details.
