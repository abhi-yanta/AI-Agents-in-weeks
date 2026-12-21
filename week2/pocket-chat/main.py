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

    if MEMORY_FILE.exists():
        with open(MEMORY_FILE, "r", encoding="utf-8") as file:
            memory.data = json.load(file)


def save_memory():
    with open (MEMORY_FILE, "w", encoding="utf-8") as file:
        json.dump(memory.show_all(), file, indent=4)

def remember_fact(key, value):
    memory.remember(key, value)
    save_memory()
    return f"Remember {key}: {value}"

def handle_remember(text):
    content = text[len("/remember "):]
    key, separator, value = content.partition(" ")

    if not separator:
        return "Usage: /remember name Abhinav"

    return remember_fact(key, value)

def handle_recall(text):
    key = text[len("/recall "):].strip()
    return memory.recall(key)

def handle_memory():
    return memory.show_all()

def ask_ai():
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        *history
    ]

    answer = reliable_chat(messages, provider=DEFAULT_PROVIDER)

    history.append({"role": "assistant", "content": answer})

    return answer
    
def send_message(text):
    history.append({"role": "user", "content": text})

    try :
        return ask_ai()

    except Exception as e:
        history.pop()
        print("API Error:", repr(e))
        if hasattr(e, "body"):
            print("Details:", e.body)
        return "Message Failed. Checked the API error above."

def handle_extract(text):
    sentence = text[len("/extract "):].strip()

    if not sentence:
        return "Usage: /extract your task here"

    task  = extract_task(sentence)

    if task is None:
        return "Task extraction failed."

    return task.model_dump()



def main():
    load_memory()
    print ("Pocket chat started! Type /help for commands.")

    while True:
        text = input ("\nYou: ").strip()

        if text == "/exit":
            save_memory()
            print("GoodBye!")
            break

        elif text == "/remember" or text.startswith("/remember"):
            print(handle_remember(text))

        elif text.startswith("/recall "):
            print(handle_recall(text))

        elif text == "/memory":
            print(handle_memory())

        elif text.startswith("/extract "):
            print(handle_extract(text))

        elif text == "/reset":
            history.clear()
            print("Chat history cleared.")

        elif text:
            print("AI:", send_message(text))


if __name__ == "__main__":
    main()
