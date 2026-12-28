import json
import sys

from week2.llm import reliable_chat
from pocket_agent.tools import calc, weather_for

# Select the provider: "gemini" or "groq"
PROVIDER = "gemini"




# 1. Declare tools using OpenAI-compatible JSON schemas
TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get the current weather for a city.",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "Name of the city"
                    }
                },
                "required": ["city"]
            }
        }
    },
    {
        
    }