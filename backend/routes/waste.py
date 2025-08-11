from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Optional

from backend.database.db import get_db
from backend.models.waste import Waste
from backend.schemas.waste import WasteCreate, WasteResponse, WasteUpdate
from backend.auth.auth_handler import get_current_user

router = APIRouter(
    prefix="/api/waste",
    tags=["waste"],
    responses={404: {"description": "Not found"}},
)

@router.post("/", response_model=WasteResponse, status_code=status.HTTP_201_CREATED)
def create_waste_entry(
    waste: WasteCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Create a new waste entry in the database"""
    db_waste = Waste(
        **waste.dict(),
        user_id=current_user["id"]
    )
    db.add(db_waste)
    db.commit()
    db.refresh(db_waste)
    return db_waste

@router.get("/", response_model=List[WasteResponse])
def get_waste_entries(
    skip: int = 0,
    limit: int = 100,
    category: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Get list of waste entries with optional category filter"""
    query = db.query(Waste)
    
    if category:
        query = query.filter(Waste.category == category)
    
    waste_entries = query.offset(skip).limit(limit).all()
    return waste_entries

@router.get("/{waste_id}", response_model=WasteResponse)
def get_waste_entry(
    waste_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Get a specific waste entry by ID"""
    waste = db.query(Waste).filter(Waste.id == waste_id).first()
    if not waste:
        raise HTTPException(status_code=404, detail="Waste entry not found")
    return waste

@router.put("/{waste_id}", response_model=WasteResponse)
def update_waste_entry(
    waste_id: int,
    waste_update: WasteUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Update a waste entry"""
    db_waste = db.query(Waste).filter(Waste.id == waste_id).first()
    if not db_waste:
        raise HTTPException(status_code=404, detail="Waste entry not found")
    
    for key, value in waste_update.dict(exclude_unset=True).items():
        setattr(db_waste, key, value)
    
    db.commit()
    db.refresh(db_waste)
    return db_waste

@router.delete("/{waste_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_waste_entry(
    waste_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Delete a waste entry"""
    db_waste = db.query(Waste).filter(Waste.id == waste_id).first()
    if not db_waste:
        raise HTTPException(status_code=404, detail="Waste entry not found")
    
    db.delete(db_waste)
    db.commit()
    return None