"""
Utility functions for agents
"""
import datetime
from typing import Dict, Any
import os
from langchain_google_genai import ChatGoogleGenerativeAI

def add_log(state: Dict[str, Any], message: str, log_type: str = "info") -> Dict[str, Any]:
    """
    Add log message to state
    
    Args:
        state: Current state dictionary
        message: Log message
        log_type: Type of log (info, success, error, warning)
        
    Returns:
        Updated state
    """
    if "logs" not in state:
        state["logs"] = []
    
    state["logs"].append({
        "message": message,
        "type": log_type,
        "timestamp": datetime.datetime.now().isoformat()
    })
    
    return state

def get_gemini_llm(temperature: float = 0.7):
    """
    Initialize Google Gemini LLM
    
    Args:
        temperature: Temperature for generation (0.0 to 1.0)
        
    Returns:
        ChatGoogleGenerativeAI instance
    """
    api_key = os.getenv("GOOGLE_API_KEY")
    
    if not api_key:
        raise ValueError(
            "GOOGLE_API_KEY not found in environment variables. "
            "Please set it in your .env file."
        )
    
    return ChatGoogleGenerativeAI(
        model="gemini-pro",
        google_api_key=api_key,
        temperature=temperature,
        convert_system_message_to_human=True
    )
