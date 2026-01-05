# 🚀 Quick Reference Card

## ⚡ Quick Start Commands

### Windows (Easiest)
```bash
# Terminal 1 - Backend
start-backend.bat

# Terminal 2 - Frontend  
start-frontend.bat
```

### Manual Start
```bash
# Terminal 1 - Backend
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python main.py

# Terminal 2 - Frontend
npm install
npm run dev
```

## 🔑 Essential Configuration

### Backend `.env` File
```env
GOOGLE_API_KEY=your_gemini_api_key_here
HOST=0.0.0.0
PORT=8000
```

**Get Gemini API Key**: https://makersuite.google.com/app/apikey

## 📡 API Endpoints

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `http://localhost:8000/health` | GET | Health check |
| `http://localhost:8000/api/test` | POST | Run tests |
| `http://localhost:8000/docs` | GET | API docs |

## 🎯 Agent Pipeline

1. **Parser** → Analyzes API spec
2. **Planner** → Creates strategy (AI)
3. **Generator** → Makes test cases (AI)
4. **Executor** → Runs tests
5. **Reporter** → Analyzes results (AI)
6. **Tooling** → Generates SDKs

## 🧪 Sample API Specs to Test

### JSONPlaceholder
```json
{
  "openapi": "3.0.0",
  "info": {"title": "JSONPlaceholder", "version": "1.0.0"},
  "servers": [{"url": "https://jsonplaceholder.typicode.com"}],
  "paths": {
    "/posts": {
      "get": {"summary": "Get posts"}
    }
  }
}
```

### ReqRes
```json
{
  "openapi": "3.0.0",
  "info": {"title": "ReqRes API", "version": "1.0.0"},
  "servers": [{"url": "https://reqres.in/api"}],
  "paths": {
    "/users": {
      "get": {"summary": "List users"}
    }
  }
}
```

## 🐛 Common Issues & Fixes

| Problem | Solution |
|---------|----------|
| Backend won't start | Check if Python is installed: `python --version` |
| "GOOGLE_API_KEY not found" | Create `.env` file in `backend/` folder |
| Frontend can't connect | Make sure backend is running on port 8000 |
| Port already in use | Change PORT in `.env` or kill process |
| Module not found | Run `pip install -r requirements.txt` |
| npm errors | Delete `node_modules` and run `npm install` |

## 📊 Project Structure (Simplified)

```
AI agent for api fyp/
├── backend/           # Python FastAPI + Agents
│   ├── agents/       # 6 AI agents
│   ├── main.py       # Server
│   └── .env          # Config (create this!)
├── src/              # React Frontend
│   └── components/   # UI components
├── start-backend.bat # Quick start
└── start-frontend.bat# Quick start
```

## 🎓 For FYP Demo

### Demo Flow
1. Open app → Load sample spec
2. Click "Run All Agents"
3. Show real-time logs
4. Explain each agent's role
5. Show AI-generated insights
6. Display generated SDKs

### Key Points to Mention
- ✅ Uses Google Gemini AI
- ✅ LangGraph orchestration
- ✅ Full-stack architecture
- ✅ Real API testing
- ✅ Auto-generates tools

## 📞 Help Resources

- **Setup Guide**: `SETUP_GUIDE.md`
- **Architecture**: `ARCHITECTURE.md`
- **Full Summary**: `PROJECT_SUMMARY.md`
- **Main README**: `README.md`

## 🔗 URLs When Running

- Frontend: http://localhost:3000 or http://localhost:5173
- Backend: http://localhost:8000
- API Docs: http://localhost:8000/docs
- Health: http://localhost:8000/health

## 💡 Pro Tips

1. **Always start backend first**, then frontend
2. **Check health endpoint** to verify backend is ready
3. **Use sample spec** for quick testing
4. **Monitor both terminals** for errors
5. **Keep Gemini API key** secret (don't commit .env)

---

**Need more help?** Check the full documentation files!
