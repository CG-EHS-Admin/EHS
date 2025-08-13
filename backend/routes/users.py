from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime
from pydantic import BaseModel

from backend.database import get_db
from backend.models import User

router = APIRouter()

# Pydantic model for creating a user
class UserCreate(BaseModel):
    username: str
    email: str
    full_name: str
    hashed_password: str
    role_id: int
    department: str | None = None
    phone: str | None = None
    extension: str | None = None
    is_active: bool = True
    is_verified: bool = True

# Pydantic model for returning a user
class UserResponse(BaseModel):
    id: int
    username: str
    email: str
    full_name: str
    role_id: int
    department: str | None
    phone: str | None
    extension: str | None
    is_active: bool
    is_verified: bool

    class Config:
        orm_mode = True

# GET all users
@router.get("/users", response_model=List[UserResponse])
def list_users(db: Session = Depends(get_db)):
    return db.query(User).all()

# GET a single user by ID
@router.get("/users/{user_id}", response_model=UserResponse)
def get_user(user_id: int, db: Session = Depends(get_db)):
    u = db.get(User, user_id)
    if not u:
        raise HTTPException(status_code=404, detail="User not found")
    return u

# POST create a new user
@router.post("/users", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    u = User(**user.dict())
    db.add(u)
    db.commit()
    db.refresh(u)
    return u

# PUT update an existing user
@router.put("/users/{user_id}", response_model=UserResponse)
def update_user(user_id: int, user: UserCreate, db: Session = Depends(get_db)):
    u = db.get(User, user_id)
    if not u:
        raise HTTPException(status_code=404, detail="User not found")
    for k, v in user.dict().items():
        setattr(u, k, v)
    u.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(u)
    return u

# DELETE a user
@router.delete("/users/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: int, db: Session = Depends(get_db)):
    u = db.get(User, user_id)
    if not u:
        raise HTTPException(status_code=404, detail="User not found")
    db.delete(u)
    db.commit()