# 🤖 Autonomous API Testing Agent - FYP Project

An AI-powered multi-agent system for autonomous API testing, analysis, and tool generation.

## 📋 Project Overview

This Final Year Project implements an intelligent **Full-Stack API testing system** that autonomously:
- Parses OpenAPI/Swagger specifications
- Generates comprehensive test plans **using Google Gemini AI**
- Creates executable test cases (positive, negative, boundary tests) **with AI intelligence**
- Executes tests against real APIs
- Generates detailed reports with **AI-powered insights and recommendations**
- Creates developer tools (Python SDK, JavaScript SDK, Postman collections)

### 🏗️ Architecture

- **Frontend**: React + Vite (User Interface)
- **Backend**: Python FastAPI + LangGraph (AI Agent Orchestration)
- **AI Engine**: Google Gemini for intelligent test generation and analysis
- **Communication**: RESTful API

## 🚀 Quick Start

### Option 1: Using Batch Scripts (Windows)

1. **Start Backend** (in Terminal 1):
```bash
start-backend.bat
```

2. **Start Frontend** (in Terminal 2):
```bash
start-frontend.bat
```

### Option 2: Manual Setup

See [SETUP_GUIDE.md](SETUP_GUIDE.md) for detailed instructions.

## 🎯 Key Features

✅ **AI-Powered Test Generation** - Gemini creates intelligent test cases  
✅ **Multi-Agent System** - 6 specialized agents working together  
✅ **LangGraph Orchestration** - Sophisticated workflow management  
✅ **Real API Testing** - Actually executes HTTP requests  
✅ **Comprehensive Reports** - AI analyzes results and provides recommendations  
✅ **Auto-Generate SDKs** - Python, JavaScript, and Postman collections

## 🏗️ Project Structure

```
AI agent for api fyp/
├── src/
│   ├── agents/              # Multi-Agent System
│   │   ├── parserAgent.js      # Parses API specifications
│   │   ├── plannerAgent.js     # Creates test plans
│   │   ├── generatorAgent.js   # Generates test cases
│   │   ├── executorAgent.js    # Executes tests
│   │   ├── reporterAgent.js    # Generates reports
│   │   └── toolingAgent.js     # Creates developer tools
│   │
│   ├── components/          # React Components
│   │   ├── APITestingAgent.jsx # Main orchestrator component
│   │   ├── AgentStep.jsx       # Pipeline step display
│   │   ├── LogsPanel.jsx       # Execution logs display
│   │   └── ResultsPanel.jsx    # Results and tools display
│   │
│   ├── data/                # Data Files
│   │   └── sampleSpec.js       # Sample OpenAPI specification
│   │
│   ├── App.jsx              # Root application component
│   ├── main.jsx             # Application entry point
│   └── index.css            # Global styles
│
├── index.html               # HTML entry point
├── package.json             # Dependencies and scripts
├── vite.config.js           # Vite configuration
└── README.md                # This file
```

## 🤖 Agent Architecture

### 1. **Parser Agent** (`parserAgent.js`)
- **Purpose**: Analyzes OpenAPI/Swagger specifications
- **Input**: API specification JSON
- **Output**: API summary with endpoints, methods, auth type
- **Logic**: Extracts and categorizes API structure

### 2. **Planner Agent** (`plannerAgent.js`)
- **Purpose**: Creates comprehensive test strategies
- **Input**: API summary from Parser
- **Output**: Test plan with categories and risk assessment
- **Logic**: Determines test coverage and prioritization

### 3. **Generator Agent** (`generatorAgent.js`)
- **Purpose**: Creates executable test cases
- **Input**: API specification and summary
- **Output**: Array of test cases with expected results
- **Logic**: Generates positive, negative, and boundary tests

### 4. **Executor Agent** (`executorAgent.js`)
- **Purpose**: Runs test cases and collects results
- **Input**: Test cases from Generator
- **Output**: Execution results with pass/fail status
- **Logic**: Simulates API calls and validates responses

### 5. **Reporter Agent** (`reporterAgent.js`)
- **Purpose**: Analyzes results and creates reports
- **Input**: Test results and original test cases
- **Output**: Comprehensive report with metrics and insights
- **Logic**: Calculates pass rates, response times, failure analysis

### 6. **Tooling Agent** (`toolingAgent.js`)
- **Purpose**: Generates developer tools
- **Input**: API specification
- **Output**: Python SDK, JavaScript SDK, Postman collection
- **Logic**: Code generation based on API structure

## 🚀 Getting Started

### Prerequisites
- Node.js (v16 or higher)
- npm or yarn

### Installation

1. **Install dependencies**:
```bash
npm install
```

2. **Run development server**:
```bash
npm run dev
```

3. **Open in browser**:
The application will automatically open at `http://localhost:3000`

### Build for Production

```bash
npm run build
```

## 📖 How to Use

1. **Load API Specification**:
   - Click "Load Sample Spec" for a demo
   - Or paste your own OpenAPI/Swagger JSON

2. **Configure (Optional)**:
   - Add base URL override
   - Add authentication token

3. **Run Agents**:
   - Click "Run All Agents"
   - Watch real-time logs as each agent executes

4. **View Results**:
   - See test metrics and detailed results
   - Download generated SDKs and tools
   - Export complete results as JSON

## 🔧 Technology Stack

- **Frontend**: React 18
- **Build Tool**: Vite
- **Icons**: Lucide React
- **Styling**: Vanilla CSS
- **Language**: JavaScript (ES6+)

## 📊 Features

### ✅ Automated Testing
- Positive test cases (happy path)
- Negative test cases (invalid input)
- Boundary test cases (edge cases)
- Security considerations

### 📈 Comprehensive Reporting
- Pass/fail metrics
- Response time analysis
- Failure root cause analysis
- Actionable recommendations

### 🛠️ Tool Generation
- **Python SDK**: Ready-to-use Python client
- **JavaScript SDK**: Modern ES6+ client
- **Postman Collection**: Import directly to Postman

### 🎨 User Interface
- Real-time execution logs
- Visual pipeline progress
- Interactive results display
- Download capabilities

## 🎓 FYP Documentation

### Key Concepts

1. **Multi-Agent Architecture**: Each agent has a specific responsibility and communicates through a defined interface

2. **Autonomous Operation**: Agents work independently but coordinate through the main orchestrator

3. **Explainability**: Every test case includes descriptions and rationale

4. **Extensibility**: Easy to add new agents or modify existing ones

### Future Enhancements

- [ ] LLM integration for intelligent test generation
- [ ] Real API execution (currently simulated)
- [ ] Machine learning for test optimization
- [ ] CI/CD pipeline integration
- [ ] Historical test result tracking
- [ ] Advanced security testing

## 📝 License

This is an academic project for Final Year Project purposes.

## 👨‍💻 Author

FYP Student - AI-Powered API Testing Agent

---

**Note**: This project demonstrates autonomous multi-agent systems for API testing. Each agent is designed to be modular, testable, and easy to understand for academic evaluation.
