from pydantic import BaseModel, EmailStr
from typing import Optional

class UserBase(BaseModel):
    email: EmailStr

class UserCreate(UserBase):
    username: str  # Add username
    password: str

class UserLogin(BaseModel):  # Modified to accept username instead of email
    username: str
    password: str

class UserResponse(UserBase):
    id: int
    username: str  # Add username
    role: Optional[str] = None  # Add role

    class Config:
        orm_mode = True
