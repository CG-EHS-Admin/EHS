from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from backend.database import get_db
from backend.models.icpoes_hno3_icv import IcpoesHno3Icv
from pydantic import BaseModel

router = APIRouter()

class IcpoesHno3IcvCreate(BaseModel):
    # Add all required fields from your model here
    pass

@router.get("/icpoes-hno3-icv", response_model=List[dict])
def list_icv(db: Session = Depends(get_db)):
    return [i.to_dict() for i in db.query(IcpoesHno3Icv).all()]

@router.get("/icpoes-hno3-icv/{icv_id}", response_model=dict)
def get_icv(icv_id: int, db: Session = Depends(get_db)):
    i = db.query(IcpoesHno3Icv).get(icv_id)
    if not i:
        raise HTTPException(status_code=404, detail="ICV not found")
    return i.to_dict()

@router.post("/icpoes-hno3-icv", response_model=dict, status_code=status.HTTP_201_CREATED)
def create_icv(icv: IcpoesHno3IcvCreate, db: Session = Depends(get_db)):
    i = IcpoesHno3Icv(**icv.dict())
    db.add(i)
    db.commit()
    db.refresh(i)
    return i.to_dict()

@router.put("/icpoes-hno3-icv/{icv_id}", response_model=dict)
def update_icv(icv_id: int, icv: IcpoesHno3IcvCreate, db: Session = Depends(get_db)):
    i = db.query(IcpoesHno3Icv).get(icv_id)
    if not i:
        raise HTTPException(status_code=404, detail="ICV not found")
    for k, v in icv.dict().items():
        setattr(i, k, v)
    db.commit()
    return i.to_dict()

@router.delete("/icpoes-hno3-icv/{icv_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_icv(icv_id: int, db: Session = Depends(get_db)):
    i = db.query(IcpoesHno3Icv).get(icv_id)
    if not i:
        raise HTTPException(status_code=404, detail="ICV not found")
    db.delete(i)
    db.commit()