from models import Priority, TaskStatus, TaskCreateRequest
from fastapi import FastAPI

app = FastAPI()

tasks = []


@app.get("/tasks/options")
def get_task_options():
    return {
        "priority": Priority.__members__,
        "status": TaskStatus.__members__,
    }


@app.get("/tasks", response_model=list[TaskCreateRequest])
def get_tasks(priority: Priority | None = None, status: TaskStatus | None = None):

    result = tasks

    if priority is not None:
        result = [task for task in result if task.priority == priority]
    if status is not None:
        result = [task for task in result if task.status == status]
    return result


@app.post("/tasks", response_model=TaskCreateRequest, status_code=201)
def create_task(data: TaskCreateRequest):
    tasks.append(data)
    return data
