from sqlmodel import Session, select
from app.models import Note, Task
from app.schemas import NoteCreate,TaskCreate,UpdateTask

def create_note (db: Session, note: NoteCreate):
    db_note = Note(title=note.title, content=note.content)
    db.add(db_note)
    db.commit()
    db.refresh(db_note)
    return db_note
def get_notes (db: Session, q: str=None, limit: int =10,offset: int=0 ):
    query=select(Note)
    if q:
        query=query.where(Note.title.contains(q))
    notes = db.exec(query.limit(limit).offset(offset)).all()
    return notes
def get_note (db: Session, note_id: int):
    return db.get(Note, note_id)
def update_note (db:Session, note_id: int, note: NoteCreate):
    db_note = db.get(Note, note_id)
    if not db_note:
        return None
    db_note.title = note.title
    db_note.content = note.content
    db.add(db_note)
    db.commit()
    db.refresh(db_note)
    return db_note
def delete_note(db: Session, note_id: int):
    db_note = db.get(Note, note_id)
    if not db_note:
        return None
    db.delete(db_note)
    db.commit()
    return True
def create_task (db: Session, task: TaskCreate):
    db_task = Task(text = task.text, done = task.done, due_date = task.due_date)
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task
def get_tasks(db: Session):
    return db.exec(select(Task)).all()
def update_task (db: Session, task_id: int, task: UpdateTask):
    db_task = db.get(Task, task_id)
    if not db_task:
        return None
    db_task.done = task.done
    db.commit()
    db.refresh(db_task)
    return db_task
def delete_task(db: Session, task_id: int):
    db_task = db.get(Task,task_id)
    if not db_task:
        return None
    db.delete(db_task)
    db.commit()
    return True