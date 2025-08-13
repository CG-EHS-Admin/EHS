from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime
from pydantic import BaseModel

from backend.database import get_db
from backend.models import Role

router = APIRouter()

# Pydantic model for creating/updating a role
class RoleCreate(BaseModel):
    name: str
    description: str | None = None

# Pydantic model for returning a role
class RoleResponse(BaseModel):
    id: int
    name: str
    description: str | None
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True

# GET all roles
@router.get("/roles", response_model=List[RoleResponse])
def list_roles(db: Session = Depends(get_db)):
    return db.query(Role).all()

# GET a single role by ID
@router.get("/roles/{role_id}", response_model=RoleResponse)
def get_role(role_id: int, db: Session = Depends(get_db)):
    role = db.get(Role, role_id)
    if not role:
        raise HTTPException(status_code=404, detail="Role not found")
    return role

# POST create a new role
@router.post("/roles", response_model=RoleResponse, status_code=status.HTTP_201_CREATED)
def create_role(role: RoleCreate, db: Session = Depends(get_db)):
    existing = db.query(Role).filter_by(name=role.name).first()
    if existing:
        raise HTTPException(status_code=400, detail="Role name already exists")
    new_role = Role(**role.dict())
    db.add(new_role)
    db.commit()
    db.refresh(new_role)
    return new_role

# PUT update an existing role
@router.put("/roles/{role_id}", response_model=RoleResponse)
def update_role(role_id: int, role: RoleCreate, db: Session = Depends(get_db)):
    existing = db.get(Role, role_id)
    if not existing:
        raise HTTPException(status_code=404, detail="Role not found")
    for k, v in role.dict().items():
        setattr(existing, k, v)
    existing.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(existing)
    return existing

# DELETE a role
@router.delete("/roles/{role_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_role(role_id: int, db: Session = Depends(get_db)):
    role = db.get(Role, role_id)
    if not role:
        raise HTTPException(status_code=404, detail="Role not found")
    db.delete(role)
    db.commit()
