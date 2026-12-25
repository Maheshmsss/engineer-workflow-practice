from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()

tasks = []

class TaskCreate(BaseModel):
    title: str = Field(min_length=1)
    description: str = ""

@app.post("/tasks", status_code=201)
def create_task(task: TaskCreate):

    new_task = {
        "id": len(tasks) + 1,
        "title": task.title,
        "description": task.description,
        "completed": False
    }

    tasks.append(new_task)

    return new_task