from pydantic import BaseModel, Field
from enum import Enum
from datetime import datetime

class TaskStatus(str, Enum):
  todo = "todo"
  doing = "doing"
  done = "done"

class TaskCreate(BaseModel):
  title: str = Field(min_length=1, max_length=200)
  description: str | None = Field(default=None, max_length=2000)
  status: TaskStatus = TaskStatus.todo
  priority: int = Field(default=3, ge=1, le=5)

class TaskSummary(BaseModel):
  id: int
  title: str
  status: TaskStatus
  priority: int

class TaskDetail(TaskSummary):
  description: str
  created_at: datetime
  updated_at: datetime