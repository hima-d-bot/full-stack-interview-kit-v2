from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..core.db import get_db
from ..repos import tasks_repo
from .. import schemas

router = APIRouter(prefix="/tasks", tags=["tasks"])

@router.get("/")
def read_tasks(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    # BUG #3: Pagination parameters swapped in the repository call
    # Plausible mistake: passing (limit, skip) instead of (skip, limit)
    tasks = tasks_repo.get_tasks(db, skip=limit, limit=skip)
    total = tasks_repo.get_total_tasks(db)
    
    # BUG #6: Integration contract mismatch
    # Frontend expects {"data": {"items": [...], "pagination": {...}}}
    # Backend returns {"items": [...], "pagination": {...}} directly
    return {
        "items": [dict(t) for t in tasks],
        "pagination": {
            "skip": skip,
            "limit": limit,
            "total": total
        }
    }
