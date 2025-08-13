from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from backend.database import get_db
from backend.models.pipette_log import PipetteLog
from pydantic import BaseModel

router = APIRouter()

class PipetteLogCreate(BaseModel):
    pipette_id: str
    description: str = None
    manufacturer: str = None
    model: str = None
    serial_number: str = None
    min_volume: float = None
    max_volume: float = None
    pipette_type: str
    calibration_date: str
    calibration_passed: bool
    service_required: bool = None
    next_calibration_due: str = None
    is_active: bool
    is_in_service: bool
    notes: str = None
    calibrated_by: int

@router.get("/pipette-log", response_model=List[dict])
def list_pipettes(db: Session = Depends(get_db)):
    return [p.to_dict() for p in db.query(PipetteLog).all()]

@router.get("/pipette-log/{pipette_id}", response_model=dict)
def get_pipette(pipette_id: int, db: Session = Depends(get_db)):
    pipette = db.query(PipetteLog).get(pipette_id)
    if not pipette:
        raise HTTPException(status_code=404, detail="Pipette not found")
    return pipette.to_dict()

@router.post("/pipette-log", response_model=dict, status_code=status.HTTP_201_CREATED)
def create_pipette(pipette: PipetteLogCreate, db: Session = Depends(get_db)):
    p = PipetteLog(**pipette.dict())
    db.add(p)
    db.commit()
    db.refresh(p)
    return p.to_dict()

@router.put("/pipette-log/{pipette_id}", response_model=dict)
def update_pipette(pipette_id: int, pipette: PipetteLogCreate, db: Session = Depends(get_db)):
    p = db.query(PipetteLog).get(pipette_id)
    if not p:
        raise HTTPException(status_code=404, detail="Pipette not found")
    for k, v in pipette.dict().items():
        setattr(p, k, v)
    db.commit()
    return p.to_dict()

@router.delete("/pipette-log/{pipette_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_pipette(pipette_id: int, db: Session = Depends(get_db)):
    p = db.query(PipetteLog).get(pipette_id)
    if not p:
        raise HTTPException(status_code=404, detail="Pipette not found")
    db.delete(p)
    db.commit()