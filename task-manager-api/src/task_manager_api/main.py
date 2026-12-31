from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()


class CreateTask(BaseModel):
    title: str = Field(min_length=3, max_length=100)
    description: str | None = None


tasks = [
    {"id": 1, "title": "Estudar Python", "description": "Praticar funções e OOP"},
    {"id": 2, "title": "Estudar Espanhol", "description": "Praticar escrita"},
]

next_id = 3


@app.post("/tasks", status_code=201)
def create_task(task: CreateTask):
    global next_id

    task_data = task.model_dump()

    task_data["id"] = next_id
    next_id += 1

    tasks.append(task_data)

    return task_data


@app.get("/tasks/{task_id}")
def busca_por_id(task_id: int):
   for task in  tasks:
        if task_id == task["id"]:
            return task
   raise HTTPException(
       status_code=404,
      detail="Tarefa não encontrada"   
       
    )


@app.get("/tasks")
def list_tasks():
    return tasks
