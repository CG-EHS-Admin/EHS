from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from backend.database import get_db
from backend.models.icp_oes_maintenance import IcpOesMaintenance
from pydantic import BaseModel

router = APIRouter()

class IcpOesMaintenanceCreate(BaseModel):
    # Add all required fields from your model here
    pass

@router.get("/icp-oes-maintenance", response_model=List[dict])
def list_maintenance(db: Session = Depends(get_db)):
    return [m.to_dict() for m in db.query(IcpOesMaintenance).all()]

@router.get("/icp-oes-maintenance/{maintenance_id}", response_model=dict)
def get_maintenance(maintenance_id: int, db: Session = Depends(get_db)):
    m = db.query(IcpOesMaintenance).get(maintenance_id)
    if not m:
        raise HTTPException(status_code=404, detail="Maintenance not found")
    return m.to_dict()

@router.post("/icp-oes-maintenance", response_model=dict, status_code=status.HTTP_201_CREATED)
def create_maintenance(maintenance: IcpOesMaintenanceCreate, db: Session = Depends(get_db)):
    m = IcpOesMaintenance(**maintenance.dict())
    db.add(m)
    db.commit()
    db.refresh(m)
    return m.to_dict()

@router.put("/icp-oes-maintenance/{maintenance_id}", response_model=dict)
def update_maintenance(maintenance_id: int, maintenance: IcpOesMaintenanceCreate, db: Session = Depends(get_db)):
    m = db.query(IcpOesMaintenance).get(maintenance_id)
    if not m:
        raise HTTPException(status_code=404, detail="Maintenance not found")
    for k, v in maintenance.dict().items():
        setattr(m, k, v)
    db.commit()
    return m.to_dict()

@router.delete("/icp-oes-maintenance/{maintenance_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_maintenance(maintenance_id: int, db: Session = Depends(get_db)):
    m = db.query(IcpOesMaintenance).get(maintenance_id)
    if not m:
        raise HTTPException(status_code=404, detail="Maintenance not found")
    db.delete(m)
    db.commit()