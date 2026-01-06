from sqlalchemy.orm import Session
from sqlalchemy import text
from .. import schemas
from datetime import datetime

def get_tasks(db: Session, skip: int = 0, limit: int = 10):
    # BUG #4: Unstable SQL ordering (no deterministic tie-breaker)
    # When multiple tasks have the same created_at, the order is non-deterministic
    # which causes issues with pagination.
    query = text("SELECT * FROM tasks ORDER BY created_at DESC LIMIT :limit OFFSET :skip")
    result = db.execute(query, {"limit": limit, "skip": skip})
    return result.fetchall()

def get_total_tasks(db: Session):
    return db.execute(text("SELECT COUNT(*) FROM tasks")).scalar()

def create_task(db: Session, task: schemas.TaskCreate):
    # Simplified for the sake of the challenge
    now = datetime.utcnow()
    query = text("INSERT INTO tasks (title, description, status, created_at) VALUES (:title, :description, :status, :created_at)")
    db.execute(query, {
        "title": task.title,
        "description": task.description,
        "status": task.status,
        "created_at": now
    })
    db.commit()
