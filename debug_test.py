import os
from dotenv import load_dotenv
load_dotenv()

print("Step 1: imports OK")

try:
    from langchain_google_genai import ChatGoogleGenerativeAI
    from langchain_core.messages import HumanMessage
    print("Step 2: langchain imports OK")

    llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash", google_api_key=os.getenv("GEMINI_API_KEY"))
    print("Step 3: LLM created OK")

    result = llm.invoke([HumanMessage(content="say hello in one word")])
    print("Step 4: LLM response:", result.content)

except Exception as e:
    print("ERROR:", type(e).__name__, str(e))

try:
    from langchain_tavily import TavilySearch
    print("Step 5: Tavily import OK")

    tool = TavilySearch(max_results=2)
    result = tool.invoke({"query": "wedding songs"})
    print("Step 6: Tavily result:", result)

except Exception as e:
    print("Tavily ERROR:", type(e).__name__, str(e))
