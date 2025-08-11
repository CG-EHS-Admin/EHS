from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Optional

from backend.database.db import get_db
from backend.models.maintenance import Maintenance
from backend.schemas.maintenance import MaintenanceCreate, MaintenanceResponse, MaintenanceUpdate
from backend.auth.auth_handler import get_current_user

router = APIRouter(
    prefix="/api/maintenance",
    tags=["maintenance"],
    responses={404: {"description": "Not found"}},
)

@router.post("/", response_model=MaintenanceResponse, status_code=status.HTTP_201_CREATED)
def create_maintenance(
    maintenance: MaintenanceCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Create a new maintenance record in the database"""
    db_maintenance = Maintenance(
        **maintenance.dict(),
        user_id=current_user["id"]
    )
    db.add(db_maintenance)
    db.commit()
    db.refresh(db_maintenance)
    return db_maintenance

@router.get("/", response_model=List[MaintenanceResponse])
def get_maintenance_records(
    skip: int = 0,
    limit: int = 100,
    equipment_id: Optional[int] = None,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Get list of maintenance records with optional equipment filter"""
    query = db.query(Maintenance)
    
    if equipment_id:
        query = query.filter(Maintenance.equipment_id == equipment_id)
    
    maintenance_records = query.offset(skip).limit(limit).all()
    return maintenance_records

@router.get("/{maintenance_id}", response_model=MaintenanceResponse)
def get_maintenance(
    maintenance_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Get a specific maintenance record by ID"""
    maintenance = db.query(Maintenance).filter(Maintenance.id == maintenance_id).first()
    if not maintenance:
        raise HTTPException(status_code=404, detail="Maintenance record not found")
    return maintenance

@router.put("/{maintenance_id}", response_model=MaintenanceResponse)
def update_maintenance(
    maintenance_id: int,
    maintenance_update: MaintenanceUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Update a maintenance record"""
    db_maintenance = db.query(Maintenance).filter(Maintenance.id == maintenance_id).first()
    if not db_maintenance:
        raise HTTPException(status_code=404, detail="Maintenance record not found")
    
    for key, value in maintenance_update.dict(exclude_unset=True).items():
        setattr(db_maintenance, key, value)
    
    db.commit()
    db.refresh(db_maintenance)
    return db_maintenance

@router.delete("/{maintenance_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_maintenance(
    maintenance_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Delete a maintenance record"""
    db_maintenance = db.query(Maintenance).filter(Maintenance.id == maintenance_id).first()
    if not db_maintenance:
        raise HTTPException(status_code=404, detail="Maintenance record not found")
    
    db.delete(db_maintenance)
    db.commit()
    return None