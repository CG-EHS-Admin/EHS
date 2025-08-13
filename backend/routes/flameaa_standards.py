from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from backend.database import get_db
from backend.models.users import Users
from pydantic import BaseModel

router = APIRouter()

class UserCreate(BaseModel):
    username: str
    email: str
    full_name: str
    hashed_password: str
    role: str
    department: str = None
    phone: str = None
    extension: str = None
    is_active: bool = True
    is_verified: bool = True

@router.get("/users", response_model=List[dict])
def list_users(db: Session = Depends(get_db)):
    return [u.to_dict() for u in db.query(User).all()]

@router.get("/users/{user_id}", response_model=dict)
def get_user(user_id: int, db: Session = Depends(get_db)):
    u = db.query(User).get(user_id)
    if not u:
        raise HTTPException(status_code=404, detail="User not found")
    return u.to_dict()

@router.post("/users", response_model=dict, status_code=status.HTTP_201_CREATED)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    u = User(**user.dict())
    db.add(u)
    db.commit()
    db.refresh(u)
    return u.to_dict()

@router.put("/users/{user_id}", response_model=dict)
def update_user(user_id: int, user: UserCreate, db: Session = Depends(get_db)):
    u = db.query(User).get(user_id)
    if not u:
        raise HTTPException(status_code=404, detail="User not found")
    for k, v in user.dict().items():
        setattr(u, k, v)
    db.commit()
    return u.to_dict()

@router.delete("/users/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: int, db: Session = Depends(get_db)):
    u = db.query(User).get(user_id)
    if not u:
        raise HTTPException(status_code=404, detail="User not found")
    db.delete(u)
    db.commit()