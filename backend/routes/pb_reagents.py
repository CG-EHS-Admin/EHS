from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from backend.database import get_db
from backend.models.pb_reagents import PbReagent
from pydantic import BaseModel

router = APIRouter()

class PbReagentCreate(BaseModel):
    # Add all required fields from your model here
    pass

@router.get("/pb-reagents", response_model=List[dict])
def list_pb_reagents(db: Session = Depends(get_db)):
    return [p.to_dict() for p in db.query(PbReagent).all()]

@router.get("/pb-reagents/{reagent_id}", response_model=dict)
def get_pb_reagent(reagent_id: int, db: Session = Depends(get_db)):
    p = db.query(PbReagent).get(reagent_id)
    if not p:
        raise HTTPException(status_code=404, detail="Pb reagent not found")
    return p.to_dict()

@router.post("/pb-reagents", response_model=dict, status_code=status.HTTP_201_CREATED)
def create_pb_reagent(reagent: PbReagentCreate, db: Session = Depends(get_db)):
    p = PbReagent(**reagent.dict())
    db.add(p)
    db.commit()
    db.refresh(p)
    return p.to_dict()

@router.put("/pb-reagents/{reagent_id}", response_model=dict)
def update_pb_reagent(reagent_id: int, reagent: PbReagentCreate, db: Session = Depends(get_db)):
    p = db.query(PbReagent).get(reagent_id)
    if not p:
        raise HTTPException(status_code=404, detail="Pb reagent not found")
    for k, v in reagent.dict().items():
        setattr(p, k, v)
    db.commit()
    return p.to_dict()

@router.delete("/pb-reagents/{reagent_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_pb_reagent(reagent_id: int, db: Session = Depends(get_db)):
    p = db.query(PbReagent).get(reagent_id)
    if not p:
        raise HTTPException(status_code=404, detail="Pb reagent not found")
    db.delete(p)
    db.commit()