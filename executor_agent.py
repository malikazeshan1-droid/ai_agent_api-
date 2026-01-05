"""
Executor Agent
Executes test cases against the actual API
"""
import requests
from typing import Dict, Any
import time
from .utils import add_log

def executor_agent(state: Dict[str, Any]) -> Dict[str, Any]:
    """
    Execute test cases against the API
    
    Args:
        state: Current workflow state
        
    Returns:
        Updated state with execution results
    """
    print("🚀 Executor Agent: Running tests...")
    add_log(state, "🚀 Executing test cases...", "info")
    
    if not state.get("test_cases"):
        add_log(state, "⚠️ No test cases available", "warning")
        return state
    
    test_cases = state["test_cases"]
    base_url = state.get("parsed_api", {}).get("api_summary", {}).get("base_url", "http://localhost")
    auth_token = state.get("auth_token")
    
    results = []
    
    # Limit execution to prevent too many requests
    max_tests = min(len(test_cases), 10)
    
    for i, test in enumerate(test_cases[:max_tests]):
        try:
            # Construct URL
            endpoint = test.get("endpoint", "/")
            url = f"{base_url}{endpoint}"
            
            # Prepare headers
            headers = {"Content-Type": "application/json"}
            if auth_token:
                headers["Authorization"] = f"Bearer {auth_token}"
            
            # Execute request
            method = test.get("method", "GET").upper()
            request_body = test.get("request_body", {})
            expected_status = test.get("expected_status", 200)
            
            start_time = time.time()
            
            if method == "GET":
                response = requests.get(url, headers=headers, timeout=5)
            elif method == "POST":
                response = requests.post(url, json=request_body, headers=headers, timeout=5)
            elif method == "PUT":
                response = requests.put(url, json=request_body, headers=headers, timeout=5)
            elif method == "DELETE":
                response = requests.delete(url, headers=headers, timeout=5)
            elif method == "PATCH":
                response = requests.patch(url, json=request_body, headers=headers, timeout=5)
            else:
                response = requests.request(method, url, json=request_body, headers=headers, timeout=5)
            
            response_time = int((time.time() - start_time) * 1000)  # Convert to ms
            
            # Determine if test passed
            passed = response.status_code == expected_status
            
            result = {
                "test_id": test.get("test_id", f"TC{i+1}"),
                "status": "PASS" if passed else "FAIL",
                "actual_status_code": response.status_code,
                "expected_status_code": expected_status,
                "response_time": response_time,
                "issues": "" if passed else f"Expected {expected_status}, got {response.status_code}"
            }
            
            results.append(result)
            
            log_msg = f"{'✅' if passed else '❌'} {test.get('test_id')}: {test.get('description')}"
            add_log(state, log_msg, "success" if passed else "error")
            
        except requests.Timeout:
            results.append({
                "test_id": test.get("test_id", f"TC{i+1}"),
                "status": "ERROR",
                "actual_status_code": 0,
                "expected_status_code": test.get("expected_status", 200),
                "response_time": 5000,
                "issues": "Request timeout (5s)"
            })
            add_log(state, f"❌ {test.get('test_id')}: Timeout", "error")
            
        except requests.ConnectionError:
            results.append({
                "test_id": test.get("test_id", f"TC{i+1}"),
                "status": "ERROR",
                "actual_status_code": 0,
                "expected_status_code": test.get("expected_status", 200),
                "response_time": 0,
                "issues": "Connection error - API may be unreachable"
            })
            add_log(state, f"❌ {test.get('test_id')}: Connection error", "error")
            
        except Exception as e:
            results.append({
                "test_id": test.get("test_id", f"TC{i+1}"),
                "status": "ERROR",
                "actual_status_code": 0,
                "expected_status_code": test.get("expected_status", 200),
                "response_time": 0,
                "issues": f"Error: {str(e)}"
            })
            add_log(state, f"❌ {test.get('test_id')}: {str(e)}", "error")
    
    state["execution_results"] = results
    
    passed_count = sum(1 for r in results if r["status"] == "PASS")
    total_count = len(results)
    
    add_log(
        state, 
        f"✅ Execution complete: {passed_count}/{total_count} tests passed", 
        "success"
    )
    
    return state
