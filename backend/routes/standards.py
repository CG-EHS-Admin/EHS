from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from pydantic import BaseModel
from backend.database import get_db
from backend.models import (
    MMStandards, FlameAAStandards, MercuryStandardsPrepLog
)

router = APIRouter()

# ---------------- MM Standards ----------------

class MMStandardCreate(BaseModel):
    prefix: str
    ehs_id: str
    parent_inventory_id: int | None = None
    parent_ehs_id: str
    parent_exp_date: str
    parent_concentration: str
    diluent_ehs_id: str
    stock_vol: float
    units: str
    final_vol: float
    final_concentration: float
    pipette_id: int
    is_active: bool
    notes: str | None = None
    prepared_by: int
    expiration: str

@router.get("/mm-standards", response_model=List[dict])
def list_mm_standards(db: Session = Depends(get_db)):
    return [m.to_dict() for m in db.query(MMStandards).all()]

@router.get("/mm-standards/{standard_id}", response_model=dict)
def get_mm_standard(standard_id: int, db: Session = Depends(get_db)):
    m = db.query(MMStandards).get(standard_id)
    if not m:
        raise HTTPException(status_code=404, detail="Standard not found")
    return m.to_dict()

@router.post("/mm-standards", response_model=dict, status_code=status.HTTP_201_CREATED)
def create_mm_standard(standard: MMStandardCreate, db: Session = Depends(get_db)):
    m = MMStandards(**standard.dict())
    db.add(m)
    db.commit()
    db.refresh(m)
    return m.to_dict()

@router.put("/mm-standards/{standard_id}", response_model=dict)
def update_mm_standard(standard_id: int, standard: MMStandardCreate, db: Session = Depends(get_db)):
    m = db.query(MMStandards).get(standard_id)
    if not m:
        raise HTTPException(status_code=404, detail="Standard not found")
    for k, v in standard.dict().items():
        setattr(m, k, v)
    db.commit()
    return m.to_dict()

@router.delete("/mm-standards/{standard_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_mm_standard(standard_id: int, db: Session = Depends(get_db)):
    m = db.query(MMStandards).get(standard_id)
    if not m:
        raise HTTPException(status_code=404, detail="Standard not found")
    db.delete(m)
    db.commit()

# ---------------- FlameAA Standards ----------------

class FlameAAStandardCreate(MMStandardCreate):
    station: int
    hno3_25_ehs_id: str

@router.get("/flameaa-standards", response_model=List[dict])
def list_flameaa_standards(db: Session = Depends(get_db)):
    return [f.to_dict() for f in db.query(FlameAAStandards).all()]

@router.get("/flameaa-standards/{standard_id}", response_model=dict)
def get_flameaa_standard(standard_id: int, db: Session = Depends(get_db)):
    f = db.query(FlameAAStandards).get(standard_id)
    if not f:
        raise HTTPException(status_code=404, detail="Standard not found")
    return f.to_dict()

@router.post("/flameaa-standards", response_model=dict, status_code=status.HTTP_201_CREATED)
def create_flameaa_standard(standard: FlameAAStandardCreate, db: Session = Depends(get_db)):
    f = FlameAAStandards(**standard.dict())
    db.add(f)
    db.commit()
    db.refresh(f)
    return f.to_dict()

@router.put("/flameaa-standards/{standard_id}", response_model=dict)
def update_flameaa_standard(standard_id: int, standard: FlameAAStandardCreate, db: Session = Depends(get_db)):
    f = db.query(FlameAAStandards).get(standard_id)
    if not f:
        raise HTTPException(status_code=404, detail="Standard not found")
    for k, v in standard.dict().items():
        setattr(f, k, v)
    db.commit()
    return f.to_dict()

@router.delete("/flameaa-standards/{standard_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_flameaa_standard(standard_id: int, db: Session = Depends(get_db)):
    f = db.query(FlameAAStandards).get(standard_id)
    if not f:
        raise HTTPException(status_code=404, detail="Standard not found")
    db.delete(f)
    db.commit()

# ---------------- Mercury Standards ----------------

class MercuryStandardCreate(MMStandardCreate):
    pass  # Same fields as MMStandardCreate

@router.get("/mercury-standards", response_model=List[dict])
def list_mercury_standards(db: Session = Depends(get_db)):
    return [m.to_dict() for m in db.query(MercuryStandardsPrepLog).all()]

@router.get("/mercury-standards/{standard_id}", response_model=dict)
def get_mercury_standard(standard_id: int, db: Session = Depends(get_db)):
    m = db.query(MercuryStandardsPrepLog).get(standard_id)
    if not m:
        raise HTTPException(status_code=404, detail="Standard not found")
    return m.to_dict()

@router.post("/mercury-standards", response_model=dict, status_code=status.HTTP_201_CREATED)
def create_mercury_standard(standard: MercuryStandardCreate, db: Session = Depends(get_db)):
    m = MercuryStandardsPrepLog(**standard.dict())
    db.add(m)
    db.commit()
    db.refresh(m)
    return m.to_dict()

@router.put("/mercury-standards/{standard_id}", response_model=dict)
def update_mercury_standard(standard_id: int, standard: MercuryStandardCreate, db: Session = Depends(get_db)):
    m = db.query(MercuryStandardsPrepLog).get(standard_id)
    if not m:
        raise HTTPException(status_code=404, detail="Standard not found")
    for k, v in standard.dict().items():
        setattr(m, k, v)
    db.commit()
    return m.to_dict()

@router.delete("/mercury-standards/{standard_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_mercury_standard(standard_id: int, db: Session = Depends(get_db)):
    m = db.query(MercuryStandardsPrepLog).get(standard_id)
    if not m:
        raise HTTPException(status_code=404, detail="Standard not found")
    db.delete(m)
    db.commit()