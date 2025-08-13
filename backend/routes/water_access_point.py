from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from backend.database import get_db
from backend.models.water_access_point import WaterAccessPoint
from pydantic import BaseModel

router = APIRouter()

class WaterAccessPointCreate(BaseModel):
    # Add all required fields from your model here
    pass

@router.get("/water-access-point", response_model=List[dict])
def list_access_points(db: Session = Depends(get_db)):
    return [w.to_dict() for w in db.query(WaterAccessPoint).all()]

@router.get("/water-access-point/{point_id}", response_model=dict)
def get_access_point(point_id: int, db: Session = Depends(get_db)):
    w = db.query(WaterAccessPoint).get(point_id)
    if not w:
        raise HTTPException(status_code=404, detail="Access point not found")
    return w.to_dict()

@router.post("/water-access-point", response_model=dict, status_code=status.HTTP_201_CREATED)
def create_access_point(point: WaterAccessPointCreate, db: Session = Depends(get_db)):
    w = WaterAccessPoint(**point.dict())
    db.add(w)
    db.commit()
    db.refresh(w)
    return w.to_dict()

@router.put("/water-access-point/{point_id}", response_model=dict)
def update_access_point(point_id: int, point: WaterAccessPointCreate, db: Session = Depends(get_db)):
    w = db.query(WaterAccessPoint).get(point_id)
    if not w:
        raise HTTPException(status_code=404, detail="Access point not found")
    for k, v in point.dict().items():
        setattr(w, k, v)
    db.commit()
    return w.to_dict()

@router.delete("/water-access-point/{point_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_access_point(point_id: int, db: Session = Depends(get_db)):
    w = db.query(WaterAccessPoint).get(point_id)
    if not w:
        raise HTTPException(status_code=404, detail="Access point not found")
    db.delete(w)
    db.commit()