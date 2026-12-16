from enum import Enum
from pydantic import BaseModel, Field, model_validator
from datetime import date


class Priority(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    URGENT = "urgent"


class TaskStatus(str, Enum):
    TODO = "todo"
    IN_PROGRESS = "in_progress"
    DONE = "done"


class TaskCreateRequest(BaseModel):
    title: str = Field(min_length=3, max_length=100)
    description: str | None = Field(default=None, max_length=500)
    estimated_hours: float = Field(ge=0, le=100)
    task_code: str = Field(pattern=r"^TSK-\d{3}$", examples=["TSK-101"])
    priority: Priority = Priority.MEDIUM
    status: TaskStatus = TaskStatus.TODO
    start_date: date
    end_date: date

    @model_validator(mode="after")
    def check_dates(self):
        if self.start_date > self.end_date:
            raise ValueError("start_date can't be after end_date")
        return self
