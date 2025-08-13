from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from pydantic import BaseModel
from backend.database import get_db
from backend.models import (
    Equipment, PipetteLog, BalanceLog,
    WaterConductivityTests, WaterAccessPoint
)

router = APIRouter(prefix="/equipment", tags=["Equipment"])

# ---------------- Equipment ----------------

class EquipmentCreate(BaseModel):
    name: str
    serial_number: str
    location: str | None = None
    status: str | None = None
    notes: str | None = None
    is_active: bool = True

@router.get("/equipment", response_model=List[dict])
def list_equipment(db: Session = Depends(get_db)):
    return [e.to_dict() for e in db.query(Equipment).all()]

@router.post("/equipment", response_model=dict, status_code=status.HTTP_201_CREATED)
def create_equipment(data: EquipmentCreate, db: Session = Depends(get_db)):
    e = Equipment(**data.dict())
    db.add(e)
    db.commit()
    db.refresh(e)
    return e.to_dict()

# ---------------- Pipette Log ----------------

class PipetteCreate(BaseModel):
    pipette_id: str
    calibration_date: str
    calibrated_by: int
    notes: str | None = None
    is_active: bool = True

@router.get("/pipettes", response_model=List[dict])
def list_pipettes(db: Session = Depends(get_db)):
    return [p.to_dict() for p in db.query(PipetteLog).all()]

@router.post("/pipettes", response_model=dict, status_code=status.HTTP_201_CREATED)
def create_pipette(data: PipetteCreate, db: Session = Depends(get_db)):
    p = PipetteLog(**data.dict())
    db.add(p)
    db.commit()
    db.refresh(p)
    return p.to_dict()

# ---------------- Balance Log ----------------

class BalanceCreate(BaseModel):
    balance_id: str
    calibration_date: str
    calibrated_by: int
    notes: str | None = None
    is_active: bool = True

@router.get("/balances", response_model=List[dict])
def list_balances(db: Session = Depends(get_db)):
    return [b.to_dict() for b in db.query(BalanceLog).all()]

@router.post("/balances", response_model=dict, status_code=status.HTTP_201_CREATED)
def create_balance(data: BalanceCreate, db: Session = Depends(get_db)):
    b = BalanceLog(**data.dict())
    db.add(b)
    db.commit()
    db.refresh(b)
    return b.to_dict()

# ---------------- Water Conductivity ----------------

class ConductivityCreate(BaseModel):
    test_date: str
    location: str
    conductivity: float
    units: str
    tested_by: int
    notes: str | None = None

@router.get("/conductivity", response_model=List[dict])
def list_conductivity(db: Session = Depends(get_db)):
    return [w.to_dict() for w in db.query(WaterConductivityTests).all()]

@router.post("/conductivity", response_model=dict, status_code=status.HTTP_201_CREATED)
def create_conductivity(data: ConductivityCreate, db: Session = Depends(get_db)):
    w = WaterConductivityTests(**data.dict())
    db.add(w)
    db.commit()
    db.refresh(w)
    return w.to_dict()

# ---------------- Water Access Point ----------------

class AccessPointCreate(BaseModel):
    location: str
    description: str | None = None
    is_active: bool = True

@router.get("/access-points", response_model=List[dict])
def list_access_points(db: Session = Depends(get_db)):
    return [a.to_dict() for a in db.query(WaterAccessPoint).all()]

@router.post("/access-points", response_model=dict, status_code=status.HTTP_201_CREATED)
def create_access_point(data: AccessPointCreate, db: Session = Depends(get_db)):
    a = WaterAccessPoint(**data.dict())
    db.add(a)
    db.commit()
    db.refresh(a)
    return a.to_dict()