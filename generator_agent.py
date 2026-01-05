"""
Generator Agent
Uses Google Gemini to generate intelligent test cases
"""
import json
from typing import Dict, Any, List
from langchain_core.messages import HumanMessage
from .utils import add_log, get_gemini_llm

def generator_agent(state: Dict[str, Any]) -> Dict[str, Any]:
    """
    Generate intelligent test cases using Google Gemini
    
    Args:
        state: Current workflow state
        
    Returns:
        Updated state with generated test cases
    """
    print("⚙️ Generator Agent: Creating test cases with Gemini...")
    add_log(state, "⚙️ Generating intelligent test cases with Gemini AI...", "info")
    
    if not state.get("parsed_api"):
        add_log(state, "⚠️ No parsed API data available", "warning")
        return state
    
    api_info = state["parsed_api"]["api_summary"]
    endpoint_details = state["parsed_api"].get("endpoint_details", [])
    
    # Create prompt for Gemini
    endpoints_info = "\n".join([
        f"- {detail['method']} {detail['path']}: {detail.get('summary', 'No description')}"
        for detail in endpoint_details[:10]  # Limit to first 10 to avoid token limits
    ])
    
    prompt = f"""You are an expert API test case generator. Create comprehensive test cases for this API.

API: {api_info['api_title']}
Base URL: {api_info['base_url']}

Endpoints:
{endpoints_info}

For each endpoint, generate test cases covering:
1. **Positive Tests**: Valid requests with expected success responses
2. **Negative Tests**: Invalid inputs, missing required fields
3. **Boundary Tests**: Edge cases, limits, special characters
4. **Security Tests**: Authentication, authorization, injection attempts

Generate test cases in this JSON array format:
[
  {{
    "test_id": "TC001",
    "description": "GET /users - Valid request returns user list",
    "method": "GET",
    "endpoint": "/users",
    "request_body": {{}},
    "expected_status": 200,
    "test_type": "positive"
  }}
]

Generate at least 3-5 test cases per endpoint. Be specific and practical."""
    
    try:
        # Initialize Gemini
        llm = get_gemini_llm(temperature=0.8)
        
        # Get response from Gemini
        message = llm.invoke([HumanMessage(content=prompt)])
        response_text = message.content
        
        # Try to extract JSON array from response
        import re
        json_match = re.search(r'\[.*\]', response_text, re.DOTALL)
        
        if json_match:
            test_cases = json.loads(json_match.group())
        else:
            # Fallback: generate basic test cases
            test_cases = generate_basic_test_cases(endpoint_details, api_info)
        
        state["test_cases"] = test_cases
        add_log(state, f"✅ Generated {len(test_cases)} test cases with Gemini AI", "success")
        
    except Exception as e:
        add_log(state, f"⚠️ Generator Agent Error: {str(e)}, using fallback", "warning")
        # Fallback to basic generation
        test_cases = generate_basic_test_cases(endpoint_details, api_info)
        state["test_cases"] = test_cases
        add_log(state, f"✅ Generated {len(test_cases)} test cases (fallback mode)", "success")
    
    return state

def generate_basic_test_cases(endpoint_details: List[Dict], api_info: Dict) -> List[Dict]:
    """
    Generate basic test cases as fallback
    
    Args:
        endpoint_details: List of endpoint information
        api_info: API summary information
        
    Returns:
        List of test case dictionaries
    """
    test_cases = []
    test_id = 1
    
    for detail in endpoint_details:
        path = detail['path']
        method = detail['method']
        
        # Positive test
        test_cases.append({
            "test_id": f"TC{test_id:03d}",
            "description": f"{method} {path} - Valid request",
            "method": method,
            "endpoint": path,
            "request_body": {} if method == "GET" else {"name": "Test User", "email": "test@example.com"},
            "expected_status": 200 if method == "GET" else 201,
            "test_type": "positive"
        })
        test_id += 1
        
        # Negative test for POST/PUT/PATCH
        if method in ["POST", "PUT", "PATCH"]:
            test_cases.append({
                "test_id": f"TC{test_id:03d}",
                "description": f"{method} {path} - Missing required fields",
                "method": method,
                "endpoint": path,
                "request_body": {},
                "expected_status": 400,
                "test_type": "negative"
            })
            test_id += 1
        
        # Boundary test for paths with parameters
        if "{" in path:
            test_cases.append({
                "test_id": f"TC{test_id:03d}",
                "description": f"{method} {path} - Non-existent resource",
                "method": method,
                "endpoint": path.replace("{id}", "99999").replace("{userId}", "99999"),
                "request_body": {},
                "expected_status": 404,
                "test_type": "boundary"
            })
            test_id += 1
    
    return test_cases
