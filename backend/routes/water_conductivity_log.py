from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from backend.database import get_db
from backend.models.water_conductivity_log import WaterConductivityLog
from pydantic import BaseModel

router = APIRouter()

class WaterConductivityLogCreate(BaseModel):
    date: str
    access_point: int
    meter_id: str
    conductivity: float
    acceptable: bool
    initials: str
    comments: str = None

@router.get("/water-conductivity-log", response_model=List[dict])
def list_water_logs(db: Session = Depends(get_db)):
    return [w.to_dict() for w in db.query(WaterConductivityLog).all()]

@router.get("/water-conductivity-log/{log_id}", response_model=dict)
def get_water_log(log_id: int, db: Session = Depends(get_db)):
    log = db.query(WaterConductivityLog).get(log_id)
    if not log:
        raise HTTPException(status_code=404, detail="Log not found")
    return log.to_dict()

@router.post("/water-conductivity-log", response_model=dict, status_code=status.HTTP_201_CREATED)
def create_water_log(log: WaterConductivityLogCreate, db: Session = Depends(get_db)):
    w = WaterConductivityLog(**log.dict())
    db.add(w)
    db.commit()
    db.refresh(w)
    return w.to_dict()

@router.put("/water-conductivity-log/{log_id}", response_model=dict)
def update_water_log(log_id: int, log: WaterConductivityLogCreate, db: Session = Depends(get_db)):
    w = db.query(WaterConductivityLog).get(log_id)
    if not w:
        raise HTTPException(status_code=404, detail="Log not found")
    for k, v in log.dict().items():
        setattr(w, k, v)
    db.commit()
    return w.to_dict()

@router.delete("/water-conductivity-log/{log_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_water_log(log_id: int, db: Session = Depends(get_db)):
    w = db.query(WaterConductivityLog).get(log_id)
    if not w:
        raise HTTPException(status_code=404, detail="Log not found")
    db.delete(w)
    db.commit()