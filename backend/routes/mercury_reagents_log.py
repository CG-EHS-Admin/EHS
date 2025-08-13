from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from backend.database import get_db
from backend.models.mercury_reagents_log import MercuryReagentsLog
from pydantic import BaseModel

router = APIRouter()

class MercuryReagentsLogCreate(BaseModel):
    # Add all required fields from your model here
    pass

@router.get("/mercury-reagents-log", response_model=List[dict])
def list_mercury_reagents(db: Session = Depends(get_db)):
    return [m.to_dict() for m in db.query(MercuryReagentsLog).all()]

@router.get("/mercury-reagents-log/{log_id}", response_model=dict)
def get_mercury_reagent(log_id: int, db: Session = Depends(get_db)):
    m = db.query(MercuryReagentsLog).get(log_id)
    if not m:
        raise HTTPException(status_code=404, detail="Log not found")
    return m.to_dict()

@router.post("/mercury-reagents-log", response_model=dict, status_code=status.HTTP_201_CREATED)
def create_mercury_reagent(log: MercuryReagentsLogCreate, db: Session = Depends(get_db)):
    m = MercuryReagentsLog(**log.dict())
    db.add(m)
    db.commit()
    db.refresh(m)
    return m.to_dict()

@router.put("/mercury-reagents-log/{log_id}", response_model=dict)
def update_mercury_reagent(log_id: int, log: MercuryReagentsLogCreate, db: Session = Depends(get_db)):
    m = db.query(MercuryReagentsLog).get(log_id)
    if not m:
        raise HTTPException(status_code=404, detail="Log not found")
    for k, v in log.dict().items():
        setattr(m, k, v)
    db.commit()
    return m.to_dict()

@router.delete("/mercury-reagents-log/{log_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_mercury_reagent(log_id: int, db: Session = Depends(get_db)):
    m = db.query(MercuryReagentsLog).get(log_id)
    if not m:
        raise HTTPException(status_code=404, detail="Log not found")
    db.delete(m)
    db.commit()