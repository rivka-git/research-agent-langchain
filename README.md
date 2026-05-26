# 🔬 Research Agent - NotebookLM בקטנה

סוכן AI שחוקר נושאים באינטרנט, מציג מקורות לאישור, ומייצר סיכום - בנוי עם LangChain, Gemini ו-Tavily.

## 🛠️ טכנולוגיות

| רכיב | טכנולוגיה |
|------|-----------|
| LLM | Google Gemini 1.5 Flash (חינמי) |
| Agent Framework | LangChain + LangGraph |
| חיפוש באינטרנט | Tavily API |
| ממשק משתמש | Gradio |
| שמירת מצב | SQLite Checkpointer |

## 🚀 הרצה

### 1. התקן תלויות
```bash
pip install -r requirements.txt
```

### 2. הגדר מפתחות API
ערוך את קובץ `.env`:
```
GEMINI_API_KEY=המפתח-מ-Google-AI-Studio
TAVILY_API_KEY=המפתח-מ-Tavily
```

- **Gemini**: https://aistudio.google.com/apikey (חינמי)
- **Tavily**: https://app.tavily.com (חינמי, 1000 חיפושים/חודש)

### 3. הרץ
```bash
python ui.py
```

פתח את הדפדפן בכתובת: http://localhost:7860

## 💡 איך זה עובד

1. **הזן נושא** - לדוגמה: "בינה מלאכותית", "שינויי אקלים"
2. **Agent מחפש** - מריץ 3-5 חיפושים אוטונומיים ב-Tavily
3. **אתה מאשר מקורות** - בוחר אילו מקורות לכלול (Human-in-the-Loop)
4. **קבל סיכום** - Agent מסכם רק מהמקורות שאישרת

## 📁 מבנה הפרויקט

```
├── agent.py      # הגדרת ה-Agent, כלים ו-checkpointer
├── session.py    # ניהול sessions וזרימת העבודה
├── ui.py         # ממשק Gradio
├── .env          # מפתחות API (לא מועלה ל-Git)
└── requirements.txt
```

## 🧪 דוגמאות לנושאים

- `התקדמויות בבינה מלאכותית 2024`
- `השפעת שינויי האקלים על החקלאות`
- `עתיד הרכבים החשמליים`
- `כיצד עובד למידת מכונה`
