from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Optional

from backend.database.db import get_db
from backend.models.chemical import Chemical
from backend.schemas.chemical import ChemicalCreate, ChemicalResponse, ChemicalUpdate
from backend.auth.auth_handler import get_current_user

router = APIRouter(
    prefix="/api/chemicals",
    tags=["chemicals"],
    responses={404: {"description": "Not found"}},
)

@router.post("/", response_model=ChemicalResponse, status_code=status.HTTP_201_CREATED)
def create_chemical(
    chemical: ChemicalCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Create a new chemical entry in the database"""
    db_chemical = Chemical(
        **chemical.dict(),
        user_id=current_user["id"]
    )
    db.add(db_chemical)
    db.commit()
    db.refresh(db_chemical)
    return db_chemical

@router.get("/", response_model=List[ChemicalResponse])
def get_chemicals(
    skip: int = 0,
    limit: int = 100,
    search: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Get list of chemicals with optional search"""
    query = db.query(Chemical)
    
    if search:
        query = query.filter(Chemical.name.contains(search))
    
    chemicals = query.offset(skip).limit(limit).all()
    return chemicals

@router.get("/{chemical_id}", response_model=ChemicalResponse)
def get_chemical(
    chemical_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Get a specific chemical by ID"""
    chemical = db.query(Chemical).filter(Chemical.id == chemical_id).first()
    if not chemical:
        raise HTTPException(status_code=404, detail="Chemical not found")
    return chemical

@router.put("/{chemical_id}", response_model=ChemicalResponse)
def update_chemical(
    chemical_id: int,
    chemical_update: ChemicalUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Update a chemical entry"""
    db_chemical = db.query(Chemical).filter(Chemical.id == chemical_id).first()
    if not db_chemical:
        raise HTTPException(status_code=404, detail="Chemical not found")
    
    for key, value in chemical_update.dict(exclude_unset=True).items():
        setattr(db_chemical, key, value)
    
    db.commit()
    db.refresh(db_chemical)
    return db_chemical

@router.delete("/{chemical_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_chemical(
    chemical_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Delete a chemical entry"""
    db_chemical = db.query(Chemical).filter(Chemical.id == chemical_id).first()
    if not db_chemical:
        raise HTTPException(status_code=404, detail="Chemical not found")
    
    db.delete(db_chemical)
    db.commit()
    return None