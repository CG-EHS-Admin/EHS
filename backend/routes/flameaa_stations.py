from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from backend.database import get_db
from backend.models.flameaa_stations import FlameAAStation
from pydantic import BaseModel

router = APIRouter()

class FlameAAStationCreate(BaseModel):
    # Add all required fields from your model here
    pass

@router.get("/flameaa-stations", response_model=List[dict])
def list_stations(db: Session = Depends(get_db)):
    return [s.to_dict() for s in db.query(FlameAAStation).all()]

@router.get("/flameaa-stations/{station_id}", response_model=dict)
def get_station(station_id: int, db: Session = Depends(get_db)):
    s = db.query(FlameAAStation).get(station_id)
    if not s:
        raise HTTPException(status_code=404, detail="Station not found")
    return s.to_dict()

@router.post("/flameaa-stations", response_model=dict, status_code=status.HTTP_201_CREATED)
def create_station(station: FlameAAStationCreate, db: Session = Depends(get_db)):
    s = FlameAAStation(**station.dict())
    db.add(s)
    db.commit()
    db.refresh(s)
    return s.to_dict()

@router.put("/flameaa-stations/{station_id}", response_model=dict)
def update_station(station_id: int, station: FlameAAStationCreate, db: Session = Depends(get_db)):
    s = db.query(FlameAAStation).get(station_id)
    if not s:
        raise HTTPException(status_code=404, detail="Station not found")
    for k, v in station.dict().items():
        setattr(s, k, v)
    db.commit()
    return s.to_dict()

@router.delete("/flameaa-stations/{station_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_station(station_id: int, db: Session = Depends(get_db)):
    s = db.query(FlameAAStation).get(station_id)
    if not s:
        raise HTTPException(status_code=404, detail="Station not found")
    db.delete(s)
    db.commit()