from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from backend.database import get_db
from backend.models.waste_items import WasteItem
from pydantic import BaseModel

router = APIRouter()

class WasteItemCreate(BaseModel):
    item_name: str
    description: str = None
    phase: str = None
    quantity: str = None
    explosive: bool = None
    flammable: bool = None
    oxidising: bool = None
    corrosive: bool = None
    toxicity: bool = None
    environment: bool = None
    hazard: bool = None
    health: bool = None
    pressure: bool = None
    waste_box_id: int

@router.get("/waste-items", response_model=List[dict])
def list_waste_items(db: Session = Depends(get_db)):
    return [i.to_dict() for i in db.query(WasteItem).all()]

@router.get("/waste-items/{item_id}", response_model=dict)
def get_waste_item(item_id: int, db: Session = Depends(get_db)):
    item = db.query(WasteItem).get(item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Waste item not found")
    return item.to_dict()

@router.post("/waste-items", response_model=dict, status_code=status.HTTP_201_CREATED)
def create_waste_item(item: WasteItemCreate, db: Session = Depends(get_db)):
    i = WasteItem(**item.dict())
    db.add(i)
    db.commit()
    db.refresh(i)
    return i.to_dict()

@router.put("/waste-items/{item_id}", response_model=dict)
def update_waste_item(item_id: int, item: WasteItemCreate, db: Session = Depends(get_db)):
    i = db.query(WasteItem).get(item_id)
    if not i:
        raise HTTPException(status_code=404, detail="Waste item not found")
    for k, v in item.dict().items():
        setattr(i, k, v)
    db.commit()
    return i.to_dict()

@router.delete("/waste-items/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_waste_item(item_id: int, db: Session = Depends(get_db)):
    i = db.query(WasteItem).get(item_id)
    if not i:
        raise HTTPException(status_code=404, detail="Waste item not found")
    db.delete(i)
    db.commit()