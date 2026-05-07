from fastapi import FastAPI, Depends, HTTPException
from app import models
from app import crud
from sqlmodel import Session
from typing import List
from app.schemas import NoteCreate, NoteRead, TaskCreate, TaskRead, UpdateTask
from app.db import get_db, create_db
app = FastAPI()

@app.on_event("startup")
def on_startup():
    create_db()

@app.post("/notes", response_model=NoteRead, status_code=201)
def create_note(note: NoteCreate, db: Session= Depends(get_db)):
    return crud.create_note(db=db, note=note)

@app.get("/notes", response_model=List[NoteRead])
def get_notes(q: str = None, limit: int = 10, offset: int = 0, db: Session= Depends(get_db)):
    return crud.get_notes(db=db, q=q, limit=limit, offset=offset)
@app.get("/notes/{note_id}", response_model= NoteRead)
def get_note(note_id: int, db: Session= Depends(get_db)):
    note = crud.get_note(db = db, note_id = note_id)
    if not note:
        raise HTTPException(status_code = 404, detail = "Note not found.")
    return note
@app.put("/notes/{note_id}", response_model = NoteRead)
def update_note(note_id: int, note: NoteCreate, db: Session = Depends(get_db)):
    updated = crud.update_note(db = db, note = note, note_id = note_id)
    if not updated:
        raise HTTPException(status_code = 404, detail = "Note not found.")
    return updated
@app.delete("/notes/{note_id}")
def delete_note(note_id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_note(db = db, note_id = note_id)
    if not deleted:
        raise HTTPException(status_code = 404, detail= "Note not found.")
    return {"message": "Note deleted successfully"}

@app.post("/tasks", response_model = TaskRead, status_code = 201)
def create_task(task: TaskCreate, db: Session = Depends(get_db)):
    return crud.create_task(task = task, db = db)
@app.get("/tasks", response_model = List[TaskRead])
def get_tasks(db: Session = Depends(get_db)):
    return crud.get_tasks(db = db)
@app.patch("/tasks/{task_id}", response_model = TaskRead)
def update_task(task_id: int, task: UpdateTask, db: Session = Depends(get_db)):
    updated = crud.update_task(task_id = task_id, task = task, db = db)
    if not updated:
        raise HTTPException(status_code = 404, detail = "Task not found.")
    return updated
@app.delete("/tasks/{task_id}")
def delete_task(task_id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_task(task_id = task_id, db = db)
    if not deleted:
        raise HTTPException(status_code = 404, detail = "Task not found.")
    return {"message": "Task deleted successfully"}