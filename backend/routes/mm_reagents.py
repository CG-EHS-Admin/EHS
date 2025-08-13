from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from backend.database import get_db
from backend.models.mm_reagents import MmReagent
from pydantic import BaseModel

router = APIRouter()

class MmReagentCreate(BaseModel):
    # Add all required fields from your model here
    pass

@router.get("/mm-reagents", response_model=List[dict])
def list_mm_reagents(db: Session = Depends(get_db)):
    return [m.to_dict() for m in db.query(MmReagent).all()]

@router.get("/mm-reagents/{reagent_id}", response_model=dict)
def get_mm_reagent(reagent_id: int, db: Session = Depends(get_db)):
    m = db.query(MmReagent).get(reagent_id)
    if not m:
        raise HTTPException(status_code=404, detail="MM reagent not found")
    return m.to_dict()

@router.post("/mm-reagents", response_model=dict, status_code=status.HTTP_201_CREATED)
def create_mm_reagent(reagent: MmReagentCreate, db: Session = Depends(get_db)):
    m = MmReagent(**reagent.dict())
    db.add(m)
    db.commit()
    db.refresh(m)
    return m.to_dict()

@router.put("/mm-reagents/{reagent_id}", response_model=dict)
def update_mm_reagent(reagent_id: int, reagent: MmReagentCreate, db: Session = Depends(get_db)):
    m = db.query(MmReagent).get(reagent_id)
    if not m:
        raise HTTPException(status_code=404, detail="MM reagent not found")
    for k, v in reagent.dict().items():
        setattr(m, k, v)
    db.commit()
    return m.to_dict()

@router.delete("/mm-reagents/{reagent_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_mm_reagent(reagent_id: int, db: Session = Depends(get_db)):
    m = db.query(MmReagent).get(reagent_id)
    if not m:
        raise HTTPException(status_code=404, detail="MM reagent not found")
    db.delete(m)
    db.commit()