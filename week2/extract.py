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

sentence = "bhai aaj raat project report finish karni hai"
task = extract_task(sentence)

print(task)
print(task.model_dump())
