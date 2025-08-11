from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Optional

from backend.database.db import get_db
from backend.models.reagent import Reagent
from backend.schemas.reagent import ReagentCreate, ReagentResponse, ReagentUpdate
from backend.auth.auth_handler import get_current_user

router = APIRouter(
    prefix="/api/reagents",
    tags=["reagents"],
    responses={404: {"description": "Not found"}},
)

@router.post("/", response_model=ReagentResponse, status_code=status.HTTP_201_CREATED)
def create_reagent(
    reagent: ReagentCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Create a new reagent entry in the database"""
    db_reagent = Reagent(
        **reagent.dict(),
        user_id=current_user["id"]
    )
    db.add(db_reagent)
    db.commit()
    db.refresh(db_reagent)
    return db_reagent

@router.get("/", response_model=List[ReagentResponse])
def get_reagents(
    skip: int = 0,
    limit: int = 100,
    search: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Get list of reagents with optional search"""
    query = db.query(Reagent)
    
    if search:
        query = query.filter(Reagent.name.contains(search))
    
    reagents = query.offset(skip).limit(limit).all()
    return reagents

@router.get("/{reagent_id}", response_model=ReagentResponse)
def get_reagent(
    reagent_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Get a specific reagent by ID"""
    reagent = db.query(Reagent).filter(Reagent.id == reagent_id).first()
    if not reagent:
        raise HTTPException(status_code=404, detail="Reagent not found")
    return reagent

@router.put("/{reagent_id}", response_model=ReagentResponse)
def update_reagent(
    reagent_id: int,
    reagent_update: ReagentUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Update a reagent entry"""
    db_reagent = db.query(Reagent).filter(Reagent.id == reagent_id).first()
    if not db_reagent:
        raise HTTPException(status_code=404, detail="Reagent not found")
    
    for key, value in reagent_update.dict(exclude_unset=True).items():
        setattr(db_reagent, key, value)
    
    db.commit()
    db.refresh(db_reagent)
    return db_reagent

@router.delete("/{reagent_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_reagent(
    reagent_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Delete a reagent entry"""
    db_reagent = db.query(Reagent).filter(Reagent.id == reagent_id).first()
    if not db_reagent:
        raise HTTPException(status_code=404, detail="Reagent not found")
    
    db.delete(db_reagent)
    db.commit()
    return None