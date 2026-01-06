from pydantic import BaseModel
from typing import List, Optional, Any
from datetime import datetime

class LabelBase(BaseModel):
    name: str
    color: str

class LabelCreate(LabelBase):
    pass

class Label(LabelBase):
    id: int

    class Config:
        from_attributes = True

class TaskBase(BaseModel):
    title: str
    description: Optional[str] = None
    status: str = "open"
    due_date: Optional[datetime] = None

class TaskCreate(TaskBase):
    label_ids: List[int] = []

class Task(TaskBase):
    id: int
    labels: List[Label] = []
    created_at: datetime

    class Config:
        from_attributes = True

class PaginationInfo(BaseModel):
    skip: int
    limit: int
    total: int

class TaskListResponse(BaseModel):
    data: Any # Using Any to allow for the intentional bug in response envelope
