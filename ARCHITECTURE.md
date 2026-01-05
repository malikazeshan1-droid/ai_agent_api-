# 🎨 System Architecture & Flow Diagrams

## 📊 Complete System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         USER INTERFACE                           │
│                    (React Frontend - Port 3000)                  │
│                                                                   │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐          │
│  │ API Spec     │  │ Real-time    │  │ Results &    │          │
│  │ Input        │  │ Logs Panel   │  │ Tools View   │          │
│  └──────────────┘  └──────────────┘  └──────────────┘          │
└───────────────────────────┬─────────────────────────────────────┘
                            │
                            │ HTTP POST /api/test
                            │ { api_spec, base_url, auth_token }
                            ▼
┌─────────────────────────────────────────────────────────────────┐
│                      FASTAPI BACKEND                             │
│                      (Port 8000)                                 │
│                                                                   │
│  ┌────────────────────────────────────────────────────────────┐ │
│  │              LangGraph Agent Pipeline                       │ │
│  │                                                             │ │
│  │  ┌──────────┐   ┌──────────┐   ┌──────────┐              │ │
│  │  │ Parser   │──▶│ Planner  │──▶│Generator │              │ │
│  │  │ Agent    │   │ Agent    │   │ Agent    │              │ │
│  │  │          │   │ (Gemini) │   │ (Gemini) │              │ │
│  │  └──────────┘   └──────────┘   └──────────┘              │ │
│  │       │              │               │                     │ │
│  │       ▼              ▼               ▼                     │ │
│  │  ┌──────────┐   ┌──────────┐   ┌──────────┐              │ │
│  │  │ Executor │──▶│ Reporter │──▶│ Tooling  │              │ │
│  │  │ Agent    │   │ Agent    │   │ Agent    │              │ │
│  │  │          │   │ (Gemini) │   │          │              │ │
│  │  └──────────┘   └──────────┘   └──────────┘              │ │
│  └────────────────────────────────────────────────────────────┘ │
└───────────────────────┬─────────────────────────────────────────┘
                        │
                        │ API Calls
                        ▼
┌─────────────────────────────────────────────────────────────────┐
│                    EXTERNAL SERVICES                             │
│                                                                   │
│  ┌──────────────────┐              ┌──────────────────┐         │
│  │  Google Gemini   │              │  Target API      │         │
│  │  (gemini-pro)    │              │  Under Test      │         │
│  └──────────────────┘              └──────────────────┘         │
└─────────────────────────────────────────────────────────────────┘
```

## 🔄 Agent Workflow Sequence

```
START
  │
  ▼
┌─────────────────────────────────────────┐
│ 1. PARSER AGENT                         │
│ ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ │
│ Input:  OpenAPI/Swagger JSON           │
│ Process: Extract endpoints, methods    │
│ Output: API structure summary          │
│ AI Used: ❌ (Rule-based)               │
└──────────────┬──────────────────────────┘
               │
               ▼
┌─────────────────────────────────────────┐
│ 2. PLANNER AGENT                        │
│ ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ │
│ Input:  API summary                     │
│ Process: Create test strategy           │
│ Output: Test plan with risk assessment │
│ AI Used: ✅ Google Gemini              │
└──────────────┬──────────────────────────┘
               │
               ▼
┌─────────────────────────────────────────┐
│ 3. GENERATOR AGENT                      │
│ ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ │
│ Input:  Test plan + API spec           │
│ Process: Generate test cases            │
│ Output: Executable test cases           │
│ AI Used: ✅ Google Gemini              │
│ Types: Positive, Negative, Boundary     │
└──────────────┬──────────────────────────┘
               │
               ▼
┌─────────────────────────────────────────┐
│ 4. EXECUTOR AGENT                       │
│ ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ │
│ Input:  Test cases                      │
│ Process: Execute HTTP requests          │
│ Output: Test results (pass/fail)        │
│ AI Used: ❌ (HTTP library)             │
└──────────────┬──────────────────────────┘
               │
               ▼
┌─────────────────────────────────────────┐
│ 5. REPORTER AGENT                       │
│ ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ │
│ Input:  Test results                    │
│ Process: Analyze and create insights    │
│ Output: Comprehensive report            │
│ AI Used: ✅ Google Gemini              │
└──────────────┬──────────────────────────┘
               │
               ▼
┌─────────────────────────────────────────┐
│ 6. TOOLING AGENT                        │
│ ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ │
│ Input:  API spec                        │
│ Process: Generate SDKs & tools          │
│ Output: Python SDK, JS SDK, Postman     │
│ AI Used: ❌ (Template-based)           │
└──────────────┬──────────────────────────┘
               │
               ▼
              END
```

## 🧠 AI Integration Points

### Where Gemini AI is Used

```
┌────────────────────────────────────────────────────────────┐
│                    GEMINI AI USAGE                          │
├────────────────────────────────────────────────────────────┤
│                                                             │
│  1. PLANNER AGENT                                          │
│     ┌─────────────────────────────────────────┐           │
│     │ Prompt: "Analyze this API and create    │           │
│     │          a comprehensive test plan..."   │           │
│     │                                          │           │
│     │ Gemini: Generates intelligent strategy  │           │
│     │         with risk assessment             │           │
│     └─────────────────────────────────────────┘           │
│                                                             │
│  2. GENERATOR AGENT                                        │
│     ┌─────────────────────────────────────────┐           │
│     │ Prompt: "Generate test cases covering   │           │
│     │          positive, negative, boundary... │           │
│     │                                          │           │
│     │ Gemini: Creates intelligent test cases  │           │
│     │         with edge cases                  │           │
│     └─────────────────────────────────────────┘           │
│                                                             │
│  3. REPORTER AGENT                                         │
│     ┌─────────────────────────────────────────┐           │
│     │ Prompt: "Analyze these test results and │           │
│     │          provide insights..."            │           │
│     │                                          │           │
│     │ Gemini: Provides root cause analysis    │           │
│     │         and recommendations              │           │
│     └─────────────────────────────────────────┘           │
│                                                             │
└────────────────────────────────────────────────────────────┘
```

## 📡 Data Flow

```
User Input (OpenAPI JSON)
        │
        ▼
┌──────────────────┐
│ Frontend React   │
│ - Validates JSON │
│ - Shows UI       │
└────────┬─────────┘
         │
         │ HTTP POST
         ▼
┌──────────────────┐
│ FastAPI Backend  │
│ - Receives spec  │
│ - Validates      │
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│ LangGraph        │
│ - Orchestrates   │
│ - State mgmt     │
└────────┬─────────┘
         │
         ├─────────────────────────────────┐
         │                                 │
         ▼                                 ▼
┌──────────────────┐            ┌──────────────────┐
│ Agents Execute   │            │ Gemini API Calls │
│ - Parse          │◄───────────│ - Planning       │
│ - Execute tests  │            │ - Generation     │
│ - Generate tools │            │ - Analysis       │
└────────┬─────────┘            └──────────────────┘
         │
         │ Results
         ▼
┌──────────────────┐
│ Backend Response │
│ - All results    │
│ - Logs           │
└────────┬─────────┘
         │
         │ JSON Response
         ▼
┌──────────────────┐
│ Frontend Display │
│ - Show results   │
│ - Display tools  │
└──────────────────┘
```

## 🔐 Authentication Flow

```
┌──────────────┐
│ User enters  │
│ Auth Token   │
└──────┬───────┘
       │
       ▼
┌──────────────────────────────┐
│ Frontend sends to backend    │
│ { auth_token: "Bearer ..." } │
└──────┬───────────────────────┘
       │
       ▼
┌──────────────────────────────┐
│ Executor Agent uses token    │
│ in HTTP headers              │
│                              │
│ Authorization: Bearer <token>│
└──────┬───────────────────────┘
       │
       ▼
┌──────────────────────────────┐
│ Target API receives          │
│ authenticated request        │
└──────────────────────────────┘
```

## 📊 State Management (LangGraph)

```
Initial State
{
  api_spec: "...",
  base_url_override: null,
  auth_token: null,
  parsed_api: null,
  test_plan: null,
  test_cases: null,
  execution_results: null,
  report: null,
  generated_tools: null,
  logs: []
}
        │
        ▼
After Parser
{
  ...
  parsed_api: {
    api_summary: {...},
    endpoint_details: [...]
  }
}
        │
        ▼
After Planner
{
  ...
  test_plan: {
    strategy: "...",
    total_tests: 20,
    risk_assessment: [...]
  }
}
        │
        ▼
After Generator
{
  ...
  test_cases: [
    {test_id: "TC001", ...},
    {test_id: "TC002", ...}
  ]
}
        │
        ▼
After Executor
{
  ...
  execution_results: [
    {test_id: "TC001", status: "PASS", ...},
    {test_id: "TC002", status: "FAIL", ...}
  ]
}
        │
        ▼
After Reporter
{
  ...
  report: {
    summary: {...},
    ai_analysis: "...",
    recommendations: [...]
  }
}
        │
        ▼
After Tooling
{
  ...
  generated_tools: {
    python_sdk: "...",
    js_sdk: "...",
    postman_collection: "..."
  }
}
```

## 🎯 For FYP Presentation

Use these diagrams to explain:

1. **System Architecture** - Show the full-stack nature
2. **Agent Workflow** - Demonstrate the pipeline
3. **AI Integration** - Highlight where Gemini is used
4. **Data Flow** - Explain how information moves
5. **State Management** - Show LangGraph's role

---

**Tip**: You can convert these ASCII diagrams to visual diagrams using tools like:
- draw.io
- Lucidchart
- Mermaid.js
- PlantUML
