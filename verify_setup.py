"""
Verification script to check project setup and API availability

Run this after setting up the project to verify everything is working correctly.
"""

import sys
import os


def check_python_version():
    """Check if Python version is 3.10+"""
    print("📌 Checking Python version...")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 10:
        print(f"   ✅ Python {version.major}.{version.minor} (Good!)")
        return True
    else:
        print(f"   ❌ Python {version.major}.{version.minor} (Requires 3.10+)")
        return False


def check_imports():
    """Check if all required packages can be imported"""
    print("\n📌 Checking required packages...")

    packages = {
        "langchain": "LangChain core",
        "langchain_core": "LangChain core utilities",
        "langgraph": "LangGraph (state management)",
        "langchain_community": "LangChain community tools",
        "langchain_anthropic": "Anthropic integration",
        "tavily_python": "Tavily search",
        "gradio": "Gradio UI",
        "dotenv": "Environment variables",
        "pydantic": "Data validation",
    }

    all_ok = True
    for package, description in packages.items():
        try:
            __import__(package)
            print(f"   ✅ {package:20} ({description})")
        except ImportError:
            print(f"   ❌ {package:20} (MISSING - run: pip install -r requirements.txt)")
            all_ok = False

    return all_ok


def check_env_file():
    """Check if .env file exists and has API keys"""
    print("\n📌 Checking environment configuration...")

    if not os.path.exists(".env"):
        print("   ❌ .env file not found")
        print("      Run: cp .env.example .env")
        print("      Then edit .env with your API keys")
        return False

    print("   ✅ .env file exists")

    # Read .env and check for keys
    with open(".env", "r") as f:
        content = f.read()

    if "ANTHROPIC_API_KEY=" in content:
        key = content.split("ANTHROPIC_API_KEY=")[1].split("\n")[0].strip()
        if key and not key.startswith("your-") and key != "":
            print("   ✅ ANTHROPIC_API_KEY configured")
        else:
            print("   ❌ ANTHROPIC_API_KEY not set (add your key to .env)")
            return False
    else:
        print("   ❌ ANTHROPIC_API_KEY missing from .env")
        return False

    if "TAVILY_API_KEY=" in content:
        key = content.split("TAVILY_API_KEY=")[1].split("\n")[0].strip()
        if key and not key.startswith("your-") and key != "":
            print("   ✅ TAVILY_API_KEY configured")
        else:
            print("   ❌ TAVILY_API_KEY not set (add your key to .env)")
            return False
    else:
        print("   ❌ TAVILY_API_KEY missing from .env")
        return False

    return True


def check_agent_initialization():
    """Test if agent can be initialized"""
    print("\n📌 Testing agent initialization...")

    try:
        # Load environment
        from dotenv import load_dotenv

        load_dotenv()

        # Try to import and initialize agent
        from agent import initialize_agent

        agent = initialize_agent()
        print("   ✅ Agent initialized successfully!")
        print(f"   ✅ LLM: {agent.llm.model_name if hasattr(agent.llm, 'model_name') else 'Claude'}")
        print(f"   ✅ Tools: {len(agent.tools)} available")
        return True

    except ImportError as e:
        print(f"   ❌ Import error: {str(e)}")
        print("      Make sure all dependencies are installed")
        return False
    except Exception as e:
        print(f"   ❌ Agent initialization error: {str(e)}")
        print("      Check your API keys in .env file")
        return False


def check_session_manager():
    """Test if session manager can be initialized"""
    print("\n📌 Testing session manager...")

    try:
        from session import SessionManager

        manager = SessionManager()
        session_id = manager.start_session("Test Topic")

        if session_id:
            print("   ✅ Session manager working")
            print(f"   ✅ Created test session: {session_id[:12]}...")
            return True
        else:
            print("   ❌ Failed to create session")
            return False

    except Exception as e:
        print(f"   ❌ Session manager error: {str(e)}")
        return False


def check_gradio():
    """Test if Gradio can be imported"""
    print("\n📌 Testing Gradio UI framework...")

    try:
        import gradio

        print(f"   ✅ Gradio {gradio.__version__} available")
        return True

    except ImportError:
        print("   ❌ Gradio not installed")
        print("      Run: pip install gradio")
        return False


def main():
    """Run all checks"""
    print("\n" + "=" * 60)
    print("🔬 NotebookLM Research Agent - Verification")
    print("=" * 60)

    results = {
        "Python Version": check_python_version(),
        "Required Packages": check_imports(),
        "Environment Config": check_env_file(),
        "Agent": check_agent_initialization(),
        "Session Manager": check_session_manager(),
        "Gradio UI": check_gradio(),
    }

    # Summary
    print("\n" + "=" * 60)
    print("📋 Verification Summary")
    print("=" * 60)

    all_passed = True
    for check, passed in results.items():
        status = "✅" if passed else "❌"
        print(f"{status} {check}")
        if not passed:
            all_passed = False

    print("\n" + "=" * 60)
    if all_passed:
        print("🎉 All checks passed! You're ready to run:")
        print("   python ui.py")
        print("\nThen open: http://localhost:7860")
    else:
        print("⚠️  Some checks failed. Please fix the issues above.")
        print("\nFor help, see GETTING_STARTED.md")

    print("=" * 60 + "\n")

    return all_passed


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
