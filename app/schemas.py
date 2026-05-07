from pydantic import BaseModel
from typing import Optional
from datetime import datetime, date

class NoteCreate(BaseModel):
    title: str
    content: str
class NoteRead(BaseModel):
    id: int
    title: str
    content: str
    created_at: datetime
    model_config = {"from_attributes": True}
class TaskCreate(BaseModel):
    text: str
    done: bool = False
    due_date: Optional[date] = None
class TaskRead(BaseModel):
    id: int
    text:str
    done: bool = False
    due_date: Optional[date] = None
    model_config = {"from_attributes": True}
class UpdateTask(BaseModel):
    done: bool