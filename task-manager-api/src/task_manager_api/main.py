from  fastapi import FastAPI

from pydantic import BaseModel, Field


app = FastAPI()

class CreateTask(BaseModel):
  title: str = Field(min_length=3, max_length=100)
  description: str | None = None  


@app.post("/tasks", status_code=201 )
def create_task(task: CreateTask):
  return {
    "title": task.title, 
    "description": task.description
  }




