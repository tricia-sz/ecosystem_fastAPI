from  fastapi import FastAPI

from pydantic import BaseModel

app = FastAPI()

class CreateTask(BaseModel):
  title: str
  description: str | None = None


@app.post("/tasks", status_code=201 )
def create_task(task: CreateTask):
  return {
    "title": task.title, 
    "description": task.description
  }




