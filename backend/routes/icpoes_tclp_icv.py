from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from backend.database import get_db
from backend.models.icpoes_tclp_icv import IcpoesTclpIcv
from pydantic import BaseModel

router = APIRouter()

class IcpoesTclpIcvCreate(BaseModel):
    # Add all required fields from your model here
    pass

@router.get("/icpoes-tclp-icv", response_model=List[dict])
def list_icv(db: Session = Depends(get_db)):
    return [i.to_dict() for i in db.query(IcpoesTclpIcv).all()]

@router.get("/icpoes-tclp-icv/{icv_id}", response_model=dict)
def get_icv(icv_id: int, db: Session = Depends(get_db)):
    i = db.query(IcpoesTclpIcv).get(icv_id)
    if not i:
        raise HTTPException(status_code=404, detail="ICV not found")
    return i.to_dict()

@router.post("/icpoes-tclp-icv", response_model=dict, status_code=status.HTTP_201_CREATED)
def create_icv(icv: IcpoesTclpIcvCreate, db: Session = Depends(get_db)):
    i = IcpoesTclpIcv(**icv.dict())
    db.add(i)
    db.commit()
    db.refresh(i)
    return i.to_dict()

@router.put("/icpoes-tclp-icv/{icv_id}", response_model=dict)
def update_icv(icv_id: int, icv: IcpoesTclpIcvCreate, db: Session = Depends(get_db)):
    i = db.query(IcpoesTclpIcv).get(icv_id)
    if not i:
        raise HTTPException(status_code=404, detail="ICV not found")
    for k, v in icv.dict().items():
        setattr(i, k, v)
    db.commit()
    return i.to_dict()

@router.delete("/icpoes-tclp-icv/{icv_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_icv(icv_id: int, db: Session = Depends(get_db)):
    i = db.query(IcpoesTclpIcv).get(icv_id)
    if not i:
        raise HTTPException(status_code=404, detail="ICV not found")
    db.delete(i)
    db.commit()