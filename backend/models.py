# backend/models.py
from typing import Optional
from sqlmodel import Field, SQLModel

class NoteBase(SQLModel):
    title: str = Field(index=True)
    content: str
    tag: str = Field(default="general", index=True)

class Note(NoteBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)

class NoteCreate(NoteBase):
    pass

class NoteRead(NoteBase):
    id: int

class TaskBase(SQLModel):
    title: str
    done: bool = Field(default=False)

class Task(TaskBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)

class TaskCreate(TaskBase):
    pass

class TaskRead(TaskBase):
    id: int