from fastapi import FastAPI
from .routers import tasks
from .core.db import init_db

app = FastAPI(title="Task Management API")

@app.on_event("startup")
def on_startup():
    init_db()

@app.get("/health")
def health_check():
    return {"status": "healthy"}

app.include_router(tasks.router)
