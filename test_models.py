import os
from dotenv import load_dotenv
load_dotenv()
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage

for model in ['gemini-2.0-flash', 'gemini-1.5-flash', 'gemini-1.5-pro', 'gemini-2.5-flash', 'gemini-2.0-flash-lite']:
    try:
        llm = ChatGoogleGenerativeAI(model=model, google_api_key=os.getenv('GEMINI_API_KEY'))
        r = llm.invoke([HumanMessage(content='hi')])
        print('WORKS:', model)
    except Exception as e:
        print('FAIL:', model, '-', str(e)[:80])
