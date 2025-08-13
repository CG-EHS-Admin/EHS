from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from backend.database import get_db
from backend.models.pb_lcs_wipe import PbLcsWipe
from pydantic import BaseModel

router = APIRouter()

class PbLcsWipeCreate(BaseModel):
    date: str
    prefix: str
    lcs_ehs_id: str
    balance_id: int
    prepared_by: int
    crm_ehs_id: str
    concentration: str
    expiration: str
    weight: float
    printed: bool = None
    printed_by: int

@router.get("/pb-lcs-wipe", response_model=List[dict])
def list_pb_lcs_wipes(db: Session = Depends(get_db)):
    return [p.to_dict() for p in db.query(PbLcsWipe).all()]

@router.get("/pb-lcs-wipe/{wipe_id}", response_model=dict)
def get_pb_lcs_wipe(wipe_id: int, db: Session = Depends(get_db)):
    wipe = db.query(PbLcsWipe).get(wipe_id)
    if not wipe:
        raise HTTPException(status_code=404, detail="Pb LCS Wipe not found")
    return wipe.to_dict()

@router.post("/pb-lcs-wipe", response_model=dict, status_code=status.HTTP_201_CREATED)
def create_pb_lcs_wipe(wipe: PbLcsWipeCreate, db: Session = Depends(get_db)):
    p = PbLcsWipe(**wipe.dict())
    db.add(p)
    db.commit()
    db.refresh(p)
    return p.to_dict()

@router.put("/pb-lcs-wipe/{wipe_id}", response_model=dict)
def update_pb_lcs_wipe(wipe_id: int, wipe: PbLcsWipeCreate, db: Session = Depends(get_db)):
    p = db.query(PbLcsWipe).get(wipe_id)
    if not p:
        raise HTTPException(status_code=404, detail="Pb LCS Wipe not found")
    for k, v in wipe.dict().items():
        setattr(p, k, v)
    db.commit()
    return p.to_dict()

@router.delete("/pb-lcs-wipe/{wipe_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_pb_lcs_wipe(wipe_id: int, db: Session = Depends(get_db)):
    p = db.query(PbLcsWipe).get(wipe_id)
    if not p:
        raise HTTPException(status_code=404, detail="Pb LCS Wipe not found")
    db.delete(p)
    db.commit()