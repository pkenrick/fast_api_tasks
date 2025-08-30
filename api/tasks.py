from fastapi import APIRouter, status
from schemas.task import TaskCreate, TaskSummary

router = APIRouter(prefix="/tasks", tags=["tasks"])

@router.post("", status_code=status.HTTP_201_CREATED)
def create_task(payload: TaskCreate):
  print("=============")
  print(payload)
  print("=============")
  return {"hello": "ok"}