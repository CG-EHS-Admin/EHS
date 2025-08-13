from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from backend.database import get_db
from backend.models.department_notes import DepartmentNote
from pydantic import BaseModel

router = APIRouter()

class DepartmentNoteCreate(BaseModel):
    title: str
    content: str
    note_type: str = "general"
    is_pinned: bool = False
    is_public: bool = True
    department: str = None
    created_by: int

@router.get("/department-notes", response_model=List[dict])
def list_notes(db: Session = Depends(get_db)):
    return [n.to_dict() for n in db.query(DepartmentNote).all()]

@router.get("/department-notes/{note_id}", response_model=dict)
def get_note(note_id: int, db: Session = Depends(get_db)):
    n = db.query(DepartmentNote).get(note_id)
    if not n:
        raise HTTPException(status_code=404, detail="Note not found")
    return n.to_dict()

@router.post("/department-notes", response_model=dict, status_code=status.HTTP_201_CREATED)
def create_note(note: DepartmentNoteCreate, db: Session = Depends(get_db)):
    n = DepartmentNote(**note.dict())
    db.add(n)
    db.commit()
    db.refresh(n)
    return n.to_dict()

@router.put("/department-notes/{note_id}", response_model=dict)
def update_note(note_id: int, note: DepartmentNoteCreate, db: Session = Depends(get_db)):
    n = db.query(DepartmentNote).get(note_id)
    if not n:
        raise HTTPException(status_code=404, detail="Note not found")
    for k, v in note.dict().items():
        setattr(n, k, v)
    db.commit()
    return n.to_dict()

@router.delete("/department-notes/{note_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_note(note_id: int, db: Session = Depends(get_db)):
    n = db.query(DepartmentNote).get(note_id)
    if not n:
        raise HTTPException(status_code=404, detail="Note not found")
    db.delete(n)
    db.commit()