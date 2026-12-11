
print("=" * 80)

import json
from pathlib import Path
from datetime import datetime

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

MODEL = "gemini-3.5-flash-lite"

SYSTEM_PROMPT = """
You are a helpful senior who explains concepts simply.
Use easy language, practical examples, and guide the user step by step.
Be patient and encouraging, and avoid technical jargon.
"""

client = genai.Client()

# Stores all conversations
history = []

# Folder for saving conversations
CHAT_DIR = Path("week2/chat_history")
CHAT_DIR.mkdir(parents=True, exist_ok=True)

def ask_gemini():

    # Convert history into Gemini-compatible messages
    contents = [
        types.Content(
            role=turn["role"],
            parts=[types.Part(text=turn["text"])]
        )
        for turn in history
    ]

    response = client.models.generate_content(
        model=MODEL,
        contents=contents,
        config=types.GenerateContentConfig(
            temperature=0.2,
            system_instruction=SYSTEM_PROMPT
        )
    )

    answer = response.text

    # Store Gemini's response
    history.append({
        "role": "model",
        "text": answer
    })

    print("\nSenior:", answer)

def reset_chat():
    history.clear()
    print("Chat history cleared.")

def save_chat():

    filename = datetime.now().strftime("%Y-%m-%d_%H-%M-%S.json")
    filepath = CHAT_DIR / filename

    with open(filepath, "w", encoding="utf-8") as file:
        json.dump(history, file, indent=4)

    print(f"Chat saved: {filepath}")

def load_chat(filename):

    filepath = Path(filename)

    # Also check inside the chat folder
    if not filepath.exists():
        filepath = CHAT_DIR / filename

    if not filepath.exists():
        print("File not found!")
        return

    try:
        with open(filepath, "r", encoding="utf-8") as file:
            loaded_history = json.load(file)

        if not isinstance(loaded_history, list) or not all(
            isinstance(turn, dict)
            and turn.get("role") in ("user", "model")
            and isinstance(turn.get("text"), str)
            for turn in loaded_history
        ):
            print("Invalid chat file!")
            return

        history.clear()
        history.extend(loaded_history)

        print("Chat loaded successfully.")

    except (json.JSONDecodeError, OSError) as error:
        print(f"Could not load chat: {error}")

def show_tokens():

    contents = [
        types.Content(
            role=turn["role"],
            parts=[types.Part(text=turn["text"])]
        )
        for turn in history
    ]

    if not contents:
        print("No conversation to count!")
        return

    result = client.models.count_tokens(
        model=MODEL,
        contents=contents
    )

    print(f"Current history tokens: {result.total_tokens}")

def main():

    print("Gemini Chat Started!")
    print("Commands: /reset, /save, /load <file>, /tokens, /exit")

    while True:

        user_input = input("\nYou: ").strip()

        if not user_input:
            continue

        if user_input == "/exit":
            print("Goodbye!")
            break

        elif user_input == "/reset":
            reset_chat()

        elif user_input == "/save":
            save_chat()

        elif user_input.startswith("/load "):
            filename = user_input[6:].strip()

            if filename:
                load_chat(filename)
            else:
                print("Usage: /load <file>")

        elif user_input == "/tokens":
            show_tokens()

        else:
            history.append({
                "role": "user",
                "text": user_input
            })

            try:
                ask_gemini()

            except Exception as error:
                history.pop()
                print(f"Error: {error}")



if __name__ == "__main__":
    main()