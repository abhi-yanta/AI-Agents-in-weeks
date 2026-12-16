from pydantic import BaseModel
from typing import Literal

class Task(BaseModel):
    title:str  
    due: str | None = None
    priority: Literal["low", "med", "high"]

task = Task(
    title="Submit DBMS assignment",
    due="Friday",
    priority="high"
)

print(task)
print(task.model_dump())
