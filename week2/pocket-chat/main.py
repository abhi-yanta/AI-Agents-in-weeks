import json 
from pathlib import Path 
from datetime import datetime

from week2.llm import reliable_chat
from week2.extract import extract_task
from pocket_agent.memory import Memory 

#Configuartion
DEFAULT_PROVIDER = "gemini"

SYSTEM_PROMPT = """
You are a helpful senoir who explains concepts simply.
Use easy language, practical examples, and guide the user step by step.
Be patient and encouraging.
"""

#Conversation History 
history = []

#Persistent Storage 
DATA_DIR = Path("week2/pocket-chat/data")
DATA_DIR.mkdir(parents=True, exist_ok=True)

CHAT_DIR =  DATA_DIR / "chats"
CHAT_DIR.mkdir(parents=True, exist_ok=True)

MEMORY_FILE = DATA_DIR / "memory.json"

memory = Memory()


def load_memory():
    global memory 

    if MEMORY_FILE.exist():
        with open(MEMORY_FILE, "r", encoding="utf-8") as filr:
            memory.data = json.load(file)


def save_memory():
    with open (MEMORY_FILE, "w", encoding="utf-8") as file:
        json.dump(memory.show_all(), file, indent=4)

def remember_fact(key, value):
    memory.remember(key, value)
    save_memory()
    return f"Remember {key}: {value}"