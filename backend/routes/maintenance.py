from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Optional
from backend.database import get_db
from backend.models import ICPOESMaintenance
from pydantic import BaseModel
from datetime import datetime

router = APIRouter(prefix="/maintenance", tags=["Maintenance"])

# Pydantic schemas
class IcpOesMaintenanceCreate(BaseModel):
    date: datetime
    icp_peripump: Optional[bool] = None
    icp_peripump_lot_white: Optional[str] = None
    icp_peripump_lot_blue: Optional[str] = None
    torch: Optional[bool] = None
    cone: Optional[bool] = None
    rinse_peripump: Optional[bool] = None
    rinse_peripump_lot: Optional[str] = None
    detector: Optional[bool] = None
    wavecal: Optional[bool] = None
    rinse_container: Optional[bool] = None
    other: Optional[str] = None
    serviced_by: int

class IcpOesMaintenanceRead(IcpOesMaintenanceCreate):
    id: int

    class Config:
        orm_mode = True

# GET all
@router.get("/icp-oes", response_model=List[IcpOesMaintenanceRead])
def list_maintenance(db: Session = Depends(get_db)):
    return db.query(ICPOESMaintenance).order_by(ICPOESMaintenance.date.desc()).all()

# GET by ID
@router.get("/icp-oes/{maintenance_id}", response_model=IcpOesMaintenanceRead)
def get_maintenance(maintenance_id: int, db: Session = Depends(get_db)):
    m = db.query(ICPOESMaintenance).get(maintenance_id)
    if not m:
        raise HTTPException(status_code=404, detail="Maintenance not found")
    return m

# POST
@router.post("/icp-oes", response_model=IcpOesMaintenanceRead, status_code=status.HTTP_201_CREATED)
def create_maintenance(maintenance: IcpOesMaintenanceCreate, db: Session = Depends(get_db)):
    m = ICPOESMaintenance(**maintenance.dict())
    db.add(m)
    db.commit()
    db.refresh(m)
    return m

# PUT
@router.put("/icp-oes/{maintenance_id}", response_model=IcpOesMaintenanceRead)
def update_maintenance(maintenance_id: int, maintenance: IcpOesMaintenanceCreate, db: Session = Depends(get_db)):
    m = db.query(ICPOESMaintenance).get(maintenance_id)
    if not m:
        raise HTTPException(status_code=404, detail="Maintenance not found")
    for k, v in maintenance.dict().items():
        setattr(m, k, v)
    db.commit()
    db.refresh(m)
    return m

# DELETE
@router.delete("/icp-oes/{maintenance_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_maintenance(maintenance_id: int, db: Session = Depends(get_db)):
    m = db.query(ICPOESMaintenance).get(maintenance_id)
    if not m:
        raise HTTPException(status_code=404, detail="Maintenance not found")
    db.delete(m)
    db.commit()