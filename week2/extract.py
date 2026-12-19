from dotenv import load_dotenv
from google import genai
from google.genai import types
from pydantic import BaseModel
from typing import Literal

load_dotenv()

MODEL = "gemini-3.5-flash-lite"
client = genai.Client()

class Task(BaseModel):
    title:str  
    due: str | None = None
    priority: Literal["low", "med", "high"]

def extract_task(sentence):
    response = client.models.generate_content(
        model = MODEL,
        contents = f"Extract a task from this sentence: {sentence}",
        config = types.GenerateContentConfig(
            response_mime_type = "application/json",
            response_schema = Task,
        ),
    )
    return Task.model_validate_json(response.text)

# sentence = "bhai aaj raat project report finish karni hai"
# task = extract_task(sentence)

# print(task)
# print(task.model_dump())

## 8 messy English + Hinglish inputs and save them to tasks.json.

sentences = [
    "Submit DBMS assignment by Friday, urgent",
    "kal tak maths homework complete karna hai",
    "remind me to call Rahul tomorrow",
    "bhai aaj raat project report finish karni hai",
    "Pay electricity bill before Monday",
    "next week presentation banana hai, high priority",
    "buy groceries",
    "send internship application by Sunday, zaroori hai"
]

tasks = []

for sentence in sentences:
    task = extract_task(sentence)
    tasks.append(task.model_dump())

    print("\nInput:", sentence)
    print("Output:",task)

with open("week2/tasks.json", "w") as file:
    import json
    json.dump(tasks, file, indent=4, ensure_ascii=False)

print("\nAll tasks saved to week2/tasks.json")
