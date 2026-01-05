# 🤖 AI API Testing Agent - Complete Setup Guide

## 📋 Project Overview

This is a **Full-Stack AI-Powered API Testing System** for your Final Year Project (FYP) that uses:
- **Frontend**: React + Vite
- **Backend**: Python FastAPI + LangGraph
- **AI**: Google Gemini for intelligent test generation and analysis

## 🏗️ Complete Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     React Frontend (Port 3000)               │
│  - User Interface                                            │
│  - Real-time logs display                                    │
│  - Results visualization                                     │
└────────────────────┬────────────────────────────────────────┘
                     │ HTTP REST API
                     ▼
┌─────────────────────────────────────────────────────────────┐
│              FastAPI Backend (Port 8000)                     │
│  - API endpoint: /api/test                                   │
│  - CORS enabled for frontend                                 │
└────────────────────┬────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────┐
│                    LangGraph Pipeline                        │
│                                                              │
│  Parser → Planner → Generator → Executor → Reporter → Tools │
│    ↓        ↓          ↓           ↓          ↓         ↓   │
│  Gemini   Gemini    Gemini      HTTP      Gemini    Code    │
│   AI       AI         AI       Requests     AI       Gen    │
└─────────────────────────────────────────────────────────────┘
```

## 📁 Project Structure

```
AI agent for api fyp/
├── backend/                    # Python Backend
│   ├── agents/
│   │   ├── __init__.py
│   │   ├── agent_graph.py     # LangGraph orchestration
│   │   ├── parser_agent.py    # API spec parser
│   │   ├── planner_agent.py   # Test planner (Gemini)
│   │   ├── generator_agent.py # Test generator (Gemini)
│   │   ├── executor_agent.py  # Test executor
│   │   ├── reporter_agent.py  # Report generator (Gemini)
│   │   ├── tooling_agent.py   # SDK generator
│   │   └── utils.py           # Utility functions
│   ├── main.py                # FastAPI application
│   ├── config.py              # Configuration
│   ├── requirements.txt       # Python dependencies
│   └── .env.example           # Environment template
│
├── src/                       # React Frontend
│   ├── agents/               # (Legacy - now uses backend)
│   ├── components/
│   │   ├── APITestingAgent.jsx
│   │   ├── AgentStep.jsx
│   │   ├── LogsPanel.jsx
│   │   └── ResultsPanel.jsx
│   ├── data/
│   │   └── sampleSpec.js
│   ├── App.jsx
│   └── main.jsx
│
├── package.json              # Node dependencies
├── vite.config.js
└── README.md
```

## 🚀 Setup Instructions

### Step 1: Setup Python Backend

1. **Navigate to backend directory**:
```bash
cd backend
```

2. **Create virtual environment** (recommended):
```bash
python -m venv venv

# Activate on Windows:
venv\Scripts\activate

# Activate on Mac/Linux:
source venv/bin/activate
```

3. **Install Python dependencies**:
```bash
pip install -r requirements.txt
```

4. **Configure environment variables**:
```bash
# Copy the example file
copy .env.example .env

# Edit .env and add your Google Gemini API key
```

**Get your Gemini API key**:
- Go to: https://makersuite.google.com/app/apikey
- Create a new API key
- Copy it to your `.env` file:

```env
GOOGLE_API_KEY=your_actual_api_key_here
HOST=0.0.0.0
PORT=8000
```

5. **Run the backend server**:
```bash
python main.py
```

You should see:
```
🤖 AI API Testing Agent Backend
================================
Server running on: http://0.0.0.0:8000
API Documentation: http://0.0.0.0:8000/docs
Health Check: http://0.0.0.0:8000/health
```

### Step 2: Setup React Frontend

1. **Open a NEW terminal** (keep backend running)

2. **Navigate to project root**:
```bash
cd "d:/AI agent for api fyp"
```

3. **Install Node dependencies** (if not done):
```bash
npm install
```

4. **Run the development server**:
```bash
npm run dev
```

The app will open at: `http://localhost:3000` or `http://localhost:5173`

## 🎯 How to Use

### Testing the System

1. **Start both servers**:
   - Terminal 1: `cd backend && python main.py` (Port 8000)
   - Terminal 2: `npm run dev` (Port 3000/5173)

2. **Open the React app** in your browser

3. **Load Sample Spec** or paste your own OpenAPI/Swagger JSON

4. **Click "Run All Agents"**

5. **Watch the magic happen**:
   - ✅ Parser Agent analyzes your API
   - ✅ Planner Agent creates test strategy (Gemini AI)
   - ✅ Generator Agent creates test cases (Gemini AI)
   - ✅ Executor Agent runs the tests
   - ✅ Reporter Agent analyzes results (Gemini AI)
   - ✅ Tooling Agent generates SDKs

6. **View Results**:
   - Test Report tab: Metrics, pass/fail rates, AI analysis
   - Generated Tools tab: Python SDK, JavaScript SDK, Postman collection

## 🤖 Agent Descriptions

### 1. Parser Agent
- **Purpose**: Analyzes OpenAPI/Swagger specifications
- **AI**: No (rule-based parsing)
- **Output**: API structure, endpoints, methods

### 2. Planner Agent
- **Purpose**: Creates comprehensive test strategy
- **AI**: ✅ Google Gemini
- **Output**: Test plan with risk assessment

### 3. Generator Agent
- **Purpose**: Generates intelligent test cases
- **AI**: ✅ Google Gemini
- **Output**: Positive, negative, boundary, security tests

### 4. Executor Agent
- **Purpose**: Runs tests against actual APIs
- **AI**: No (HTTP requests)
- **Output**: Test results with pass/fail status

### 5. Reporter Agent
- **Purpose**: Analyzes results and provides insights
- **AI**: ✅ Google Gemini
- **Output**: Comprehensive report with recommendations

### 6. Tooling Agent
- **Purpose**: Generates developer tools
- **AI**: No (code generation)
- **Output**: Python SDK, JS SDK, Postman collection

## 🔧 API Endpoints

### Backend API

**Base URL**: `http://localhost:8000`

#### Health Check
```http
GET /health
```

Response:
```json
{
  "status": "healthy",
  "gemini_configured": true,
  "endpoints": {
    "test": "/api/test",
    "health": "/health"
  }
}
```

#### Run API Tests
```http
POST /api/test
Content-Type: application/json

{
  "api_spec": "{...OpenAPI JSON...}",
  "base_url": "https://api.example.com",
  "auth_token": "optional_bearer_token"
}
```

Response:
```json
{
  "success": true,
  "data": {
    "parsed": {...},
    "plan": {...},
    "testCases": {...},
    "execution": {...},
    "report": {...},
    "tools": {...},
    "logs": [...]
  }
}
```

## 📊 Testing with Sample API

The system includes a sample OpenAPI spec for testing. You can also test with real APIs:

### Example: JSONPlaceholder API

```json
{
  "openapi": "3.0.0",
  "info": {
    "title": "JSONPlaceholder API",
    "version": "1.0.0"
  },
  "servers": [
    {"url": "https://jsonplaceholder.typicode.com"}
  ],
  "paths": {
    "/posts": {
      "get": {"summary": "Get all posts"},
      "post": {"summary": "Create a post"}
    },
    "/posts/{id}": {
      "get": {"summary": "Get post by ID"}
    }
  }
}
```

## 🐛 Troubleshooting

### Backend Issues

**Problem**: `GOOGLE_API_KEY not found`
- **Solution**: Make sure you created `.env` file and added your API key

**Problem**: `Module not found`
- **Solution**: Activate virtual environment and run `pip install -r requirements.txt`

**Problem**: Port 8000 already in use
- **Solution**: Change PORT in `.env` file or kill the process using port 8000

### Frontend Issues

**Problem**: Cannot connect to backend
- **Solution**: Make sure backend is running on port 8000
- Check: `http://localhost:8000/health`

**Problem**: CORS errors
- **Solution**: Backend already configured for CORS. Make sure frontend is on port 3000 or 5173

## 📚 For Your FYP Report

### Key Features to Highlight

1. **Multi-Agent Architecture**: 6 specialized agents working together
2. **AI Integration**: Google Gemini for intelligent test generation
3. **LangGraph**: State management and workflow orchestration
4. **Full-Stack**: React frontend + Python backend
5. **Real API Testing**: Actually executes HTTP requests
6. **Tool Generation**: Auto-generates SDKs and documentation

### Technologies Used

- **Frontend**: React 18, Vite, Lucide Icons
- **Backend**: FastAPI, Python 3.10+
- **AI/ML**: Google Gemini (gemini-pro), LangChain, LangGraph
- **HTTP**: Requests library for API testing
- **Architecture**: RESTful API, Microservices pattern

## 🎓 Academic Value

This project demonstrates:
- ✅ Autonomous agent systems
- ✅ LLM integration for intelligent automation
- ✅ Full-stack development
- ✅ API testing methodologies
- ✅ Code generation techniques
- ✅ Real-world problem solving

## 📝 License

Academic project for Final Year Project purposes.

---

**Need help?** Check the logs in both terminals for detailed error messages.
