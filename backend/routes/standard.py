from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Optional

from backend.database.db import get_db
from backend.models.standard import Standard
from backend.schemas.standard import StandardCreate, StandardResponse, StandardUpdate
from backend.auth.auth_handler import get_current_user

router = APIRouter(
    prefix="/api/standards",
    tags=["standards"],
    responses={404: {"description": "Not found"}},
)

@router.post("/", response_model=StandardResponse, status_code=status.HTTP_201_CREATED)
def create_standard(
    standard: StandardCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Create a new standard entry in the database"""
    db_standard = Standard(
        **standard.dict(),
        user_id=current_user["id"]
    )
    db.add(db_standard)
    db.commit()
    db.refresh(db_standard)
    return db_standard

@router.get("/", response_model=List[StandardResponse])
def get_standards(
    skip: int = 0,
    limit: int = 100,
    search: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Get list of standards with optional search"""
    query = db.query(Standard)
    
    if search:
        query = query.filter(Standard.name.contains(search))
    
    standards = query.offset(skip).limit(limit).all()
    return standards

@router.get("/{standard_id}", response_model=StandardResponse)
def get_standard(
    standard_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Get a specific standard by ID"""
    standard = db.query(Standard).filter(Standard.id == standard_id).first()
    if not standard:
        raise HTTPException(status_code=404, detail="Standard not found")
    return standard

@router.put("/{standard_id}", response_model=StandardResponse)
def update_standard(
    standard_id: int,
    standard_update: StandardUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Update a standard entry"""
    db_standard = db.query(Standard).filter(Standard.id == standard_id).first()
    if not db_standard:
        raise HTTPException(status_code=404, detail="Standard not found")
    
    for key, value in standard_update.dict(exclude_unset=True).items():
        setattr(db_standard, key, value)
    
    db.commit()
    db.refresh(db_standard)
    return db_standard

@router.delete("/{standard_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_standard(
    standard_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Delete a standard entry"""
    db_standard = db.query(Standard).filter(Standard.id == standard_id).first()
    if not db_standard:
        raise HTTPException(status_code=404, detail="Standard not found")
    
    db.delete(db_standard)
    db.commit()
    return None