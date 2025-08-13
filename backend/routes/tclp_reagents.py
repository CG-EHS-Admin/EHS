from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from backend.database import get_db
from backend.models.tclp_reagents import TclpReagent
from pydantic import BaseModel

router = APIRouter()

class TclpReagentCreate(BaseModel):
    # Add all required fields from your model here
    pass

@router.get("/tclp-reagents", response_model=List[dict])
def list_tclp_reagents(db: Session = Depends(get_db)):
    return [t.to_dict() for t in db.query(TclpReagent).all()]

@router.get("/tclp-reagents/{reagent_id}", response_model=dict)
def get_tclp_reagent(reagent_id: int, db: Session = Depends(get_db)):
    t = db.query(TclpReagent).get(reagent_id)
    if not t:
        raise HTTPException(status_code=404, detail="TCLP reagent not found")
    return t.to_dict()

@router.post("/tclp-reagents", response_model=dict, status_code=status.HTTP_201_CREATED)
def create_tclp_reagent(reagent: TclpReagentCreate, db: Session = Depends(get_db)):
    t = TclpReagent(**reagent.dict())
    db.add(t)
    db.commit()
    db.refresh(t)
    return t.to_dict()

@router.put("/tclp-reagents/{reagent_id}", response_model=dict)
def update_tclp_reagent(reagent_id: int, reagent: TclpReagentCreate, db: Session = Depends(get_db)):
    t = db.query(TclpReagent).get(reagent_id)
    if not t:
        raise HTTPException(status_code=404, detail="TCLP reagent not found")
    for k, v in reagent.dict().items():
        setattr(t, k, v)
    db.commit()
    return t.to_dict()

@router.delete("/tclp-reagents/{reagent_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_tclp_reagent(reagent_id: int, db: Session = Depends(get_db)):
    t = db.query(TclpReagent).get(reagent_id)
    if not t:
        raise HTTPException(status_code=404, detail="TCLP reagent not found")
    db.delete(t)
    db.commit()