from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from backend.database import get_db
from backend.models.mm_standards import MmStandard
from pydantic import BaseModel

router = APIRouter()

class MmStandardCreate(BaseModel):
    # Add all required fields from your model here
    pass

@router.get("/mm-standards", response_model=List[dict])
def list_mm_standards(db: Session = Depends(get_db)):
    return [m.to_dict() for m in db.query(MmStandard).all()]

@router.get("/mm-standards/{standard_id}", response_model=dict)
def get_mm_standard(standard_id: int, db: Session = Depends(get_db)):
    m = db.query(MmStandard).get(standard_id)
    if not m:
        raise HTTPException(status_code=404, detail="Standard not found")
    return m.to_dict()

@router.post("/mm-standards", response_model=dict, status_code=status.HTTP_201_CREATED)
def create_mm_standard(standard: MmStandardCreate, db: Session = Depends(get_db)):
    m = MmStandard(**standard.dict())
    db.add(m)
    db.commit()
    db.refresh(m)
    return m.to_dict()

@router.put("/mm-standards/{standard_id}", response_model=dict)
def update_mm_standard(standard_id: int, standard: MmStandardCreate, db: Session = Depends(get_db)):
    m = db.query(MmStandard).get(standard_id)
    if not m:
        raise HTTPException(status_code=404, detail="Standard not found")
    for k, v in standard.dict().items():
        setattr(m, k, v)
    db.commit()
    return m.to_dict()

@router.delete("/mm-standards/{standard_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_mm_standard(standard_id: int, db: Session = Depends(get_db)):
    m = db.query(MmStandard).get(standard_id)
    if not m:
        raise HTTPException(status_code=404, detail="Standard not found")
    db.delete(m)
    db.commit()