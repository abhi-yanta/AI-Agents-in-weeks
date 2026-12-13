import textwrap
from pathlib import Path 
from datetime import datetime

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

MODEL = "gemini-3.5-flash-lite"
client = genai.Client()

# Five prompt engineering expirements
experinments = [

    {
        "title": "1. Vague vs Specific",
        "task": "Explain Artificial Intelligence.",
        "A":
        ""
    }
]