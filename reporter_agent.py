"""
Reporter Agent
Uses Google Gemini to analyze test results and generate insights
"""
import json
from typing import Dict, Any
from langchain_core.messages import HumanMessage
from .utils import add_log, get_gemini_llm

def reporter_agent(state: Dict[str, Any]) -> Dict[str, Any]:
    """
    Generate comprehensive test report using Google Gemini
    
    Args:
        state: Current workflow state
        
    Returns:
        Updated state with test report
    """
    print("📊 Reporter Agent: Generating report with Gemini...")
    add_log(state, "📊 Generating comprehensive test report with Gemini AI analysis...", "info")
    
    if not state.get("execution_results"):
        add_log(state, "⚠️ No execution results available", "warning")
        return state
    
    results = state["execution_results"]
    
    # Calculate metrics
    total_tests = len(results)
    passed = sum(1 for r in results if r["status"] == "PASS")
    failed = sum(1 for r in results if r["status"] == "FAIL")
    errors = sum(1 for r in results if r["status"] == "ERROR")
    
    pass_rate = (passed / total_tests * 100) if total_tests > 0 else 0
    
    # Calculate average response time
    valid_times = [r["response_time"] for r in results if r["response_time"] > 0]
    avg_response_time = sum(valid_times) / len(valid_times) if valid_times else 0
    
    # Get failed tests for analysis
    failed_tests = [r for r in results if r["status"] in ["FAIL", "ERROR"]]
    failed_summary = "\n".join([
        f"- {t['test_id']}: {t.get('issues', 'Unknown error')}"
        for t in failed_tests[:5]
    ])
    
    # Create prompt for Gemini
    prompt = f"""You are an expert QA analyst. Analyze these API test results and provide insights.

Test Execution Summary:
- Total Tests: {total_tests}
- Passed: {passed}
- Failed: {failed}
- Errors: {errors}
- Pass Rate: {pass_rate:.1f}%
- Average Response Time: {avg_response_time:.0f}ms

Failed Tests:
{failed_summary if failed_summary else "None"}

Provide:
1. Overall assessment of API quality
2. Root cause analysis for failures
3. Specific recommendations for fixes
4. Performance observations
5. Security considerations

Be concise and actionable. Focus on the most critical issues."""
    
    try:
        # Initialize Gemini
        llm = get_gemini_llm(temperature=0.5)
        
        # Get AI analysis
        message = llm.invoke([HumanMessage(content=prompt)])
        ai_analysis = message.content
        
        # Analyze failed tests
        failed_tests_analysis = []
        for test in failed_tests[:10]:
            failed_tests_analysis.append({
                "test_id": test["test_id"],
                "root_cause": test.get("issues", "Unknown error"),
                "recommendation": get_recommendation(test)
            })
        
        # Create comprehensive report
        report = {
            "summary": {
                "total_tests": total_tests,
                "passed": passed,
                "failed": failed,
                "errors": errors,
                "pass_rate": f"{pass_rate:.2f}%",
                "avg_response_time": f"{avg_response_time:.0f}ms"
            },
            "ai_analysis": ai_analysis,
            "failed_tests_analysis": failed_tests_analysis,
            "detailed_results": results,
            "recommendations": extract_recommendations(ai_analysis)
        }
        
        state["report"] = report
        add_log(state, "✅ Comprehensive report generated with Gemini AI analysis", "success")
        
    except Exception as e:
        add_log(state, f"⚠️ Reporter Agent Error: {str(e)}, using basic report", "warning")
        
        # Fallback basic report
        report = {
            "summary": {
                "total_tests": total_tests,
                "passed": passed,
                "failed": failed,
                "errors": errors,
                "pass_rate": f"{pass_rate:.2f}%",
                "avg_response_time": f"{avg_response_time:.0f}ms"
            },
            "failed_tests_analysis": [
                {
                    "test_id": t["test_id"],
                    "root_cause": t.get("issues", "Unknown"),
                    "recommendation": "Review API implementation and error handling"
                }
                for t in failed_tests[:10]
            ],
            "detailed_results": results
        }
        
        state["report"] = report
        add_log(state, "✅ Basic report generated", "success")
    
    return state

def get_recommendation(test_result: Dict[str, Any]) -> str:
    """
    Get recommendation based on test result
    
    Args:
        test_result: Test result dictionary
        
    Returns:
        Recommendation string
    """
    issues = test_result.get("issues", "").lower()
    
    if "timeout" in issues:
        return "Optimize API performance or increase timeout threshold"
    elif "connection" in issues:
        return "Verify API endpoint is accessible and server is running"
    elif "404" in issues:
        return "Check endpoint path and ensure resource exists"
    elif "401" in issues or "403" in issues:
        return "Verify authentication credentials and permissions"
    elif "400" in issues:
        return "Review request payload and validate required fields"
    elif "500" in issues:
        return "Check server logs for internal errors and fix backend logic"
    else:
        return "Review test expectations and API implementation"

def extract_recommendations(ai_analysis: str) -> list:
    """
    Extract key recommendations from AI analysis
    
    Args:
        ai_analysis: AI-generated analysis text
        
    Returns:
        List of recommendation strings
    """
    # Simple extraction - look for numbered lists or bullet points
    lines = ai_analysis.split('\n')
    recommendations = []
    
    for line in lines:
        line = line.strip()
        if line and (line[0].isdigit() or line.startswith('-') or line.startswith('•')):
            # Clean up the line
            clean_line = line.lstrip('0123456789.-•) ').strip()
            if len(clean_line) > 10:  # Ignore very short lines
                recommendations.append(clean_line)
    
    return recommendations[:5]  # Return top 5 recommendations
