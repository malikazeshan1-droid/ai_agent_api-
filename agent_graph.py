"""
LangGraph Agent Orchestration
Coordinates all agents in the testing pipeline
"""
import json
from typing import Dict, Any, Optional
from langgraph.graph import StateGraph, END
import os

from .parser_agent import parser_agent
from .planner_agent import planner_agent
from .generator_agent import generator_agent
from .executor_agent import executor_agent
from .reporter_agent import reporter_agent
from .tooling_agent import tooling_agent

def build_agent_graph():
    """
    Build the LangGraph workflow for API testing
    
    Returns:
        Compiled LangGraph workflow
    """
    workflow = StateGraph(dict)
    
    # Add all agent nodes
    workflow.add_node("parser", parser_agent)
    workflow.add_node("planner", planner_agent)
    workflow.add_node("generator", generator_agent)
    workflow.add_node("executor", executor_agent)
    workflow.add_node("reporter", reporter_agent)
    workflow.add_node("tooling", tooling_agent)
    
    # Define sequential pipeline
    workflow.add_edge("parser", "planner")
    workflow.add_edge("planner", "generator")
    workflow.add_edge("generator", "executor")
    workflow.add_edge("executor", "reporter")
    workflow.add_edge("reporter", "tooling")
    workflow.add_edge("tooling", END)
    
    # Set entry point
    workflow.set_entry_point("parser")
    
    return workflow.compile()

def run_api_testing_agent(
    api_spec_json: str,
    base_url_override: Optional[str] = None,
    auth_token: Optional[str] = None
) -> Dict[str, Any]:
    """
    Run the autonomous API testing agent
    
    Args:
        api_spec_json: OpenAPI/Swagger specification as JSON string
        base_url_override: Optional base URL override
        auth_token: Optional authentication token
        
    Returns:
        Dictionary containing all agent results
    """
    print("🤖 Starting Autonomous API Testing Agent with LangGraph + Gemini\n")
    
    # Initialize state
    initial_state = {
        "api_spec": api_spec_json,
        "base_url_override": base_url_override,
        "auth_token": auth_token,
        "parsed_api": None,
        "test_plan": None,
        "test_cases": None,
        "execution_results": None,
        "report": None,
        "generated_tools": None,
        "logs": []
    }
    
    # Build and run the agent graph
    agent = build_agent_graph()
    final_state = agent.invoke(initial_state)
    
    # Extract data from state
    execution_results = final_state.get("execution_results", [])
    test_cases = final_state.get("test_cases", [])
    report = final_state.get("report", {})
    
    # Calculate execution summary metrics
    total_tests = len(execution_results)
    passed = sum(1 for r in execution_results if r.get("status") == "PASS")
    failed = sum(1 for r in execution_results if r.get("status") in ["FAIL", "ERROR"])
    success_rate = int((passed / total_tests * 100)) if total_tests > 0 else 0
    
    # Format execution results for frontend
    formatted_execution = {
        "total_tests": total_tests,
        "passed": passed,
        "failed": failed,
        "success_rate": success_rate,
        "results": []
    }
    
    # Match execution results with original test cases for better context
    for i, res in enumerate(execution_results):
        tc = test_cases[i] if i < len(test_cases) else {}
        formatted_execution["results"].append({
            "test_name": tc.get("description", f"Test Case {i+1}"),
            "status": res.get("status"),
            "method": tc.get("method", "GET"),
            "path": tc.get("endpoint", "/"),
            "response_time": res.get("response_time", 0),
            "status_code": res.get("actual_status_code", 0)
        })
    
    # Format report for frontend
    formatted_report = {
        "summary": report.get("ai_analysis") if isinstance(report, dict) else str(report),
        "issues": report.get("recommendations", []) if isinstance(report, dict) else []
    }
    
    # Format tools for frontend
    generated_tools = final_state.get("generated_tools", {})
    
    # Final response dictionary
    return {
        "parsed": final_state.get("parsed_api"),
        "plan": final_state.get("test_plan"),
        "testCases": {"test_cases": [tc.get("description") for tc in test_cases]},
        "execution": formatted_execution,
        "report": formatted_report,
        "tools": generated_tools,
        "logs": final_state.get("logs", [])
    }
