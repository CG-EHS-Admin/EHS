from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from backend.database import get_db
from backend.models.equipment import Equipment
from pydantic import BaseModel

router = APIRouter()

class EquipmentCreate(BaseModel):
    equipment_name: str
    model_number: str = None
    serial_number: str = None
    manufacturer: str = None
    equipment_type: str
    location: str = None
    purchase_date: str = None
    warranty_expiration: str = None
    calibration_frequency: int = None
    last_calibration: str = None
    calibrated_by: int = None
    next_calibration_due: str = None
    calibration_status: str = None
    service_provider: str = None
    service_contact: str = None
    last_service_date: str = None
    next_service_due: str = None
    is_active: bool = True
    is_in_service: bool = True
    notes: str = None

@router.get("/equipment", response_model=List[dict])
def list_equipment(db: Session = Depends(get_db)):
    return [e.to_dict() for e in db.query(Equipment).all()]

@router.get("/equipment/{equipment_id}", response_model=dict)
def get_equipment(equipment_id: int, db: Session = Depends(get_db)):
    equipment = db.query(Equipment).get(equipment_id)
    if not equipment:
        raise HTTPException(status_code=404, detail="Equipment not found")
    return equipment.to_dict()

@router.post("/equipment", response_model=dict, status_code=status.HTTP_201_CREATED)
def create_equipment(equipment: EquipmentCreate, db: Session = Depends(get_db)):
    eq = Equipment(**equipment.dict())
    db.add(eq)
    db.commit()
    db.refresh(eq)
    return eq.to_dict()

@router.put("/equipment/{equipment_id}", response_model=dict)
def update_equipment(equipment_id: int, equipment: EquipmentCreate, db: Session = Depends(get_db)):
    eq = db.query(Equipment).get(equipment_id)
    if not eq:
        raise HTTPException(status_code=404, detail="Equipment not found")
    for k, v in equipment.dict().items():
        setattr(eq, k, v)
    db.commit()
    return eq.to_dict()

@router.delete("/equipment/{equipment_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_equipment(equipment_id: int, db: Session = Depends(get_db)):
    eq = db.query(Equipment).get(equipment_id)
    if not eq:
        raise HTTPException(status_code=404, detail="Equipment not found")
    db.delete(eq)
    db.commit()