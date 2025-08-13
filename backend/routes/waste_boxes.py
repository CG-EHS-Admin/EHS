from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from backend.database import get_db
from backend.models.waste_boxes import WasteBox
from pydantic import BaseModel

router = APIRouter()

class WasteBoxCreate(BaseModel):
    box_id: str
    box_type: str = None
    size: str = None
    location: str

@router.get("/waste-boxes", response_model=List[dict])
def list_waste_boxes(db: Session = Depends(get_db)):
    return [b.to_dict() for b in db.query(WasteBox).all()]

@router.get("/waste-boxes/{box_id}", response_model=dict)
def get_waste_box(box_id: int, db: Session = Depends(get_db)):
    box = db.query(WasteBox).get(box_id)
    if not box:
        raise HTTPException(status_code=404, detail="Waste box not found")
    return box.to_dict()

@router.post("/waste-boxes", response_model=dict, status_code=status.HTTP_201_CREATED)
def create_waste_box(box: WasteBoxCreate, db: Session = Depends(get_db)):
    b = WasteBox(**box.dict())
    db.add(b)
    db.commit()
    db.refresh(b)
    return b.to_dict()

@router.put("/waste-boxes/{box_id}", response_model=dict)
def update_waste_box(box_id: int, box: WasteBoxCreate, db: Session = Depends(get_db)):
    b = db.query(WasteBox).get(box_id)
    if not b:
        raise HTTPException(status_code=404, detail="Waste box not found")
    for k, v in box.dict().items():
        setattr(b, k, v)
    db.commit()
    return b.to_dict()

@router.delete("/waste-boxes/{box_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_waste_box(box_id: int, db: Session = Depends(get_db)):
    b = db.query(WasteBox).get(box_id)
    if not b:
        raise HTTPException(status_code=404, detail="Waste box not found")
    db.delete(b)
    db.commit()