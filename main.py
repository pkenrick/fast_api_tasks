from datetime import datetime
from fastapi import FastAPI
from pydantic import BaseModel
from api.tasks import router as tasks_router

app = FastAPI(title="Task API", version="0.0.1")

app.include_router(tasks_router)

class HealthResponse(BaseModel):
    status: str
    time: str

@app.get("/healthz", response_model=HealthResponse)
def healthz():
  return {"status": "ok", "time": datetime.utcnow().isoformat()}

print("Yooooooo")
for r in app.routes:
    print("ROUTE:", getattr(r, "path", r))