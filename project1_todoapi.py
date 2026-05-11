from fastapi import FastAPI
from pydantic import BaseModel

app=FastAPI()
tasks =[]

class Task(BaseModel):
    title: str
    completed: bool = False

@app.get("/")
def home():
    return {"message":"my firstapi app"}

@app.get("/tasks")
def get_tasks():
    return tasks

@app.post("/tasks")
def create_task(task: Task):
    tasks.append(task)
    return {"message":"task added successfully"}

@app.put("/tasks/{task_id}")
def update_task(task_id: int, updated_task: Task):
    if task_id < len(tasks):
        tasks[task_id]=updated_task
        return {"message":"updated"}
    return {"error":"task not found"}

@app.delete("/tasks/{task_id}")
def del_task(task_id: int):
    if task_id < len(tasks):
        deleted = tasks.pop(task_id)
        return {"message":"deleted "}
