"""
Parser Agent
Analyzes OpenAPI/Swagger specifications and extracts API structure
"""
import json
from typing import Dict, Any
from .utils import add_log

def parser_agent(state: Dict[str, Any]) -> Dict[str, Any]:
    """
    Parse API specification and extract endpoints, methods, and metadata
    
    Args:
        state: Current workflow state
        
    Returns:
        Updated state with parsed API information
    """
    print("🔍 Parser Agent: Analyzing API specification...")
    add_log(state, "🔍 Parsing API specification...", "info")
    
    try:
        # Parse JSON specification
        spec = json.loads(state.get("api_spec", "{}"))
        
        # Extract endpoints and methods
        endpoints = []
        methods = []
        endpoint_details = []
        
        for path, path_item in spec.get("paths", {}).items():
            for method, operation in path_item.items():
                if method.lower() in ["get", "post", "put", "delete", "patch", "options", "head"]:
                    endpoints.append(path)
                    methods.append(method.upper())
                    
                    # Extract detailed endpoint information
                    endpoint_details.append({
                        "path": path,
                        "method": method.upper(),
                        "summary": operation.get("summary", ""),
                        "description": operation.get("description", ""),
                        "parameters": operation.get("parameters", []),
                        "requestBody": operation.get("requestBody", {}),
                        "responses": operation.get("responses", {})
                    })
        
        # Get base URL
        base_url = state.get("base_url_override")
        if not base_url:
            servers = spec.get("servers", [])
            base_url = servers[0].get("url", "http://localhost") if servers else "http://localhost"
        
        # Create parsed result
        parsed_result = {
            "api_summary": {
                "endpoints": list(set(endpoints)),
                "methods": list(set(methods)),
                "total_endpoints": len(endpoints),
                "base_url": base_url,
                "api_title": spec.get("info", {}).get("title", "Unknown API"),
                "api_version": spec.get("info", {}).get("version", "1.0.0"),
                "auth_type": "Bearer" if state.get("auth_token") else "None"
            },
            "endpoint_details": endpoint_details
        }
        
        state["parsed_api"] = parsed_result
        add_log(
            state, 
            f"✅ Found {len(list(set(endpoints)))} unique endpoints with {len(endpoint_details)} operations", 
            "success"
        )
        
    except json.JSONDecodeError as e:
        add_log(state, f"❌ JSON Parse Error: {str(e)}", "error")
        state["parsed_api"] = None
    except Exception as e:
        add_log(state, f"❌ Parser Error: {str(e)}", "error")
        state["parsed_api"] = None
    
    return state
