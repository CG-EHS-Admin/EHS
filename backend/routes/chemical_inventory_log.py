from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from backend.database import get_db
from backend.models.chemical_inventory_log import ChemicalInventoryLog
from pydantic import BaseModel

router = APIRouter()

class ChemicalInventoryLogCreate(BaseModel):
    # Add all required fields from your model here
    # Example:
    # chemical_name: str
    # quantity: float
    # unit: str
    # location: str
    # ...etc
    pass

@router.get("/chemical-inventory-log", response_model=List[dict])
def list_chemicals(db: Session = Depends(get_db)):
    return [c.to_dict() for c in db.query(ChemicalInventoryLog).all()]

@router.get("/chemical-inventory-log/{chemical_id}", response_model=dict)
def get_chemical(chemical_id: int, db: Session = Depends(get_db)):
    c = db.query(ChemicalInventoryLog).get(chemical_id)
    if not c:
        raise HTTPException(status_code=404, detail="Chemical not found")
    return c.to_dict()

@router.post("/chemical-inventory-log", response_model=dict, status_code=status.HTTP_201_CREATED)
def create_chemical(chemical: ChemicalInventoryLogCreate, db: Session = Depends(get_db)):
    c = ChemicalInventoryLog(**chemical.dict())
    db.add(c)
    db.commit()
    db.refresh(c)
    return c.to_dict()

@router.put("/chemical-inventory-log/{chemical_id}", response_model=dict)
def update_chemical(chemical_id: int, chemical: ChemicalInventoryLogCreate, db: Session = Depends(get_db)):
    c = db.query(ChemicalInventoryLog).get(chemical_id)
    if not c:
        raise HTTPException(status_code=404, detail="Chemical not found")
    for k, v in chemical.dict().items():
        setattr(c, k, v)
    db.commit()
    return c.to_dict()

@router.delete("/chemical-inventory-log/{chemical_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_chemical(chemical_id: int, db: Session = Depends(get_db)):
    c = db.query(ChemicalInventoryLog).get(chemical_id)
    if not c:
        raise HTTPException(status_code=404, detail="Chemical not found")
    db.delete(c)
    db.commit()