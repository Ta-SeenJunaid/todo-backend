from pydantic import BaseModel
from datetime import datetime

class TodoCreate(BaseModel):
    title: str
    description: str | None = None
    is_completed: bool = False

class TodoUpdate(BaseModel):
    title: str
    description: str | None = None
    is_completed: bool

class TodoResponse(BaseModel):
    id: int
    title: str
    description: str | None
    is_completed: bool
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True
