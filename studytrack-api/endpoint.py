from fastapi import APIRouter, HTTPException
from pydantic import BaseModel


router = APIRouter()


class TaskCreate(BaseModel):
    title: str
    description: str | None = None


class TaskUpdate(BaseModel):
    title: str
    description: str | None = None
    completed: bool = False


tasks = []

next_id = 1


@router.post("/tasks")
def create_task(task_data: TaskCreate):
    global next_id

    new_task = {
        "id": next_id,
        "title": task_data.title,
        "description": task_data.description,
        "completed": False,
    }

    tasks.append(new_task)

    next_id += 1

    return new_task


@router.get("/tasks")
def get_all_tasks():
    return tasks


@router.get("/tasks/{task_id}")
def get_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            return task

    raise HTTPException(status_code=404, detail="Task not found")


@router.put("/tasks/{task_id}")
def update_task(task_id: int, task_data: TaskUpdate):
    for task in tasks:
        if task["id"] == task_id:
            task.update(task_data.model_dump())
            return task

    raise HTTPException(status_code=404, detail="Task not found")


@router.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            return {"message": "Task deleted successfully"}

    raise HTTPException(status_code=404, detail="Task not found")
