```python
print("=" * 80)
```

This prints 80 equals signs to create a large header-style separator in the terminal.

```python
import json
from pathlib import Path
from datetime import datetime
```

- `json` converts Python lists and dictionaries to JSON and back.
- `Path` provides platform-safe file and folder paths.
- `datetime` provides the current date and time for timestamped chat filenames.

```python
from dotenv import load_dotenv
from google import genai
from google.genai import types
```

- `load_dotenv` reads environment variables from a `.env` file.
- `genai` provides the Gemini API client.
- `types` provides Gemini request structures such as `Content`, `Part`, and `GenerateContentConfig`.

```python
load_dotenv()
```

Loads configuration such as the Gemini API key from the project's `.env` file into the process environment.

```python
MODEL = "gemini-3.5-flash-lite"
```

Defines the Gemini model used for generating answers and counting tokens.

```python
SYSTEM_PROMPT = """
You are a helpful senior who explains concepts simply.
Use easy language, practical examples, and guide the user step by step.
Be patient and encouraging, and avoid technical jargon.
"""
```

The system prompt tells Gemini how to behave. It makes the model act as a patient, simple, example-based teacher.

```python
client = genai.Client()
```

Creates one Gemini API client. This is reused by the functions in the program instead of creating a new client for every request.

```python
history = []
```

Stores the complete current conversation in memory. Each item represents either a user message or a Gemini message.

```python
CHAT_DIR = Path("week2/chat_history")
CHAT_DIR.mkdir(parents=True, exist_ok=True)
```

- `CHAT_DIR` defines the folder where saved conversations will be stored.
- `mkdir()` creates the folder.
- `parents=True` creates missing parent folders.
- `exist_ok=True` prevents an error if the folder already exists.

```python
def ask_gemini():
```

Defines the function that sends the conversation to Gemini and prints the generated answer.

```python
    contents = [
        types.Content(
            role=turn["role"],
            parts=[types.Part(text=turn["text"])]
        )
        for turn in history
    ]
```

This list comprehension converts every saved history entry into Gemini's required `Content` format.

- `role` is `"user"` or `"model"`.
- `parts` contains the message text.
- `types.Part(text=turn["text"])` wraps the text in a Gemini-compatible part.
- The resulting `contents` list preserves conversation order.

```python
    response = client.models.generate_content(
        model=MODEL,
        contents=contents,
        config=types.GenerateContentConfig(
            temperature=0.2,
            system_instruction=SYSTEM_PROMPT
        )
    )
```

Sends the conversation to Gemini.

- `model` selects `gemini-3.5-flash-lite`.
- `contents` provides the chat history.
- `temperature=0.2` makes answers more focused and consistent.
- `system_instruction` supplies the teacher-style behavior instructions.

```python
    answer = response.text
```

Reads the answer text returned by Gemini.

```python
    history.append({
        "role": "model",
        "text": answer
    })
```

Adds Gemini's reply to the in-memory conversation history, so later prompts include previous context.

```python
    print("\nSenior:", answer)
```

Prints Gemini's answer with a `"Senior:"` label.

```python
def reset_chat():
    history.clear()
    print("Chat history cleared.")
```

`reset_chat()` removes every user and model message from `history` by calling `clear()`. It then confirms that the chat was reset.

```python
def save_chat():

    filename = datetime.now().strftime("%Y-%m-%d_%H-%M-%S.json")
    filepath = CHAT_DIR / filename

    with open(filepath, "w", encoding="utf-8") as file:
        json.dump(history, file, indent=4)

    print(f"Chat saved: {filepath}")
```

`save_chat()` creates a JSON filename using the current date and time. For example, it can create a name such as `2026-12-09_10-36-24.json`.

- `strftime()` formats the timestamp.
- `CHAT_DIR / filename` combines the folder and filename.
- `open(..., "w")` opens the file for writing.
- `encoding="utf-8"` supports normal text characters.
- `json.dump()` writes `history` to the file with four-space indentation.

```python
def load_chat(filename):

    filepath = Path(filename)

    if not filepath.exists():
        filepath = CHAT_DIR / filename

    if not filepath.exists():
        print("File not found!")
        return
```

`load_chat()` searches first for the exact path supplied by the user. If that path does not exist, it checks for the filename inside `week2/chat_history`. If neither location exists, it prints an error and stops.

```python
    try:
        with open(filepath, "r", encoding="utf-8") as file:
            loaded_history = json.load(file)
```

Opens the selected file and converts its JSON content back into a Python value using `json.load()`. The work is inside `try` so file and JSON errors can be handled cleanly.

```python
        if not isinstance(loaded_history, list) or not all(
            isinstance(turn, dict)
            and turn.get("role") in ("user", "model")
            and isinstance(turn.get("text"), str)
            for turn in loaded_history
        ):
            print("Invalid chat file!")
            return
```

This validation ensures the loaded file has the expected structure:

- The top-level value must be a list.
- Every item must be a dictionary.
- Every item must have a `role` of `"user"` or `"model"`.
- Every item must have a string `text` value.

Invalid files are rejected instead of damaging the current conversation.

```python
        history.clear()
        history.extend(loaded_history)

        print("Chat loaded successfully.")
```

Clears the current conversation and replaces it with the validated loaded messages.

```python
    except (json.JSONDecodeError, OSError) as error:
        print(f"Could not load chat: {error}")
```

Catches invalid JSON and file-reading errors, then prints a readable error message.

- `JSONDecodeError` means the file is not valid JSON.
- `OSError` covers related file-system failures.

```python
def show_tokens():

    contents = [
        types.Content(
            role=turn["role"],
            parts=[types.Part(text=turn["text"])]
        )
        for turn in history
    ]
```

`show_tokens()` converts the current history into Gemini-compatible message content, just like `ask_gemini()`.

```python
    if not contents:
        print("No conversation to count!")
        return
```

If the chat history is empty, it prints a message and exits the function without calling Gemini.

```python
    result = client.models.count_tokens(
        model=MODEL,
        contents=contents
    )

    print(f"Current history tokens: {result.total_tokens}")
```

Requests a token count for the current conversation and prints the result. Tokens are the units Gemini uses to measure text for processing and usage limits.

```python
def main():

    print("Gemini Chat Started!")
    print("Commands: /reset, /save, /load <file>, /tokens, /exit")
```

The `main()` function starts the interactive chat. It prints an introductory message and the available commands.

```python
    while True:

        user_input = input("\nYou: ").strip()

        if not user_input:
            continue
```

Starts an infinite loop that repeatedly prompts for input.

- `input()` reads text from the terminal.
- `strip()` removes leading and trailing whitespace.
- `continue` restarts the loop if the user entered only whitespace.

```python
        if user_input == "/exit":
            print("Goodbye!")
            break
```

When `/exit` is entered, it prints a goodbye and `break` exits the loop.

```python
        elif user_input == "/reset":
            reset_chat()

        elif user_input == "/save":
            save_chat()
```

Handles the reset and save commands.

```python
        elif user_input.startswith("/load "):
            filename = user_input[6:].strip()

            if filename:
                load_chat(filename)
            else:
                print("Usage: /load <file>")
```

Checks whether the input begins with `/load `. It removes the six-character command prefix and passes the remaining filename to `load_chat()`. If no filename is provided, it prints usage instructions.

```python
        elif user_input == "/tokens":
            show_tokens()
```

Calls `show_tokens()` when the user enters `/tokens`.

```python
        else:
            history.append({
                "role": "user",
                "text": user_input
            })
```

Any input not recognized as a command is treated as a normal chat question and appended to `history` with the role `"user"`.

```python
            try:
                ask_gemini()

            except Exception as error:
                history.pop()
                print(f"Error: {error}")
```

Calls `ask_gemini()` inside `try` so API or model errors do not crash the program.

- `except Exception as error` catches the error.
- `history.pop()` removes the latest user message because it could not receive a valid Gemini response.
- The error is printed to the terminal.

```python
if __name__ == "__main__":
    main()
```

This guard runs `main()` only when [chat.py](./chat.py) is executed directly. It prevents the interactive chat from starting when the file is imported as a module.