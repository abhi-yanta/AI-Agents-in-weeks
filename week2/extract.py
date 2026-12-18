from dotenv import load_dotenv
from google import genai
from google.genai import types
from pydantic import BaseModel
from typing import Literal

load_dotenv()

MODEl = "gemini-3.5-flash-lite"
client = genai.Client()

class Task(BaseModel):
    title:str  
    due: str | None = None
    priority: Literal["low", "med", "high"]

def extract_task(sentence):
    response = cleint.models.generate_content(
        model = MODEL,
        contents = f"Extract a task from this sentence: {sentenec}",
        config = types.GenerateContentConfig(
            response_mine_type = "application/json",
            response_schema = Task,
        ),
    )
    return Task.model_validate_json(response.text)

sentence = "Submit DBMS assignment by friday, urgent"
task = Task(
    title="Submit DBMS assignment",
    due="Friday",
    priority="high"
)



print(task)
print(task.model_dump())
