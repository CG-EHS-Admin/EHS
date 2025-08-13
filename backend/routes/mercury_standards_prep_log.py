from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from backend.database import get_db
from backend.models.mercury_standards_prep_log import MercuryStandardsPrepLog
from pydantic import BaseModel

router = APIRouter()

class MercuryStandardsPrepLogCreate(BaseModel):
    # Add all required fields from your model here
    pass

@router.get("/mercury-standards-prep-log", response_model=List[dict])
def list_prep_logs(db: Session = Depends(get_db)):
    return [m.to_dict() for m in db.query(MercuryStandardsPrepLog).all()]

@router.get("/mercury-standards-prep-log/{log_id}", response_model=dict)
def get_prep_log(log_id: int, db: Session = Depends(get_db)):
    m = db.query(MercuryStandardsPrepLog).get(log_id)
    if not m:
        raise HTTPException(status_code=404, detail="Prep log not found")
    return m.to_dict()

@router.post("/mercury-standards-prep-log", response_model=dict, status_code=status.HTTP_201_CREATED)
def create_prep_log(log: MercuryStandardsPrepLogCreate, db: Session = Depends(get_db)):
    m = MercuryStandardsPrepLog(**log.dict())
    db.add(m)
    db.commit()
    db.refresh(m)
    return m.to_dict()

@router.put("/mercury-standards-prep-log/{log_id}", response_model=dict)
def update_prep_log(log_id: int, log: MercuryStandardsPrepLogCreate, db: Session = Depends(get_db)):
    m = db.query(MercuryStandardsPrepLog).get(log_id)
    if not m:
        raise HTTPException(status_code=404, detail="Prep log not found")
    for k, v in log.dict().items():
        setattr(m, k, v)
    db.commit()
    return m.to_dict()

@router.delete("/mercury-standards-prep-log/{log_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_prep_log(log_id: int, db: Session = Depends(get_db)):
    m = db.query(MercuryStandardsPrepLog).get(log_id)
    if not m:
        raise HTTPException(status_code=404, detail="Prep log not found")
    db.delete(m)
    db.commit()