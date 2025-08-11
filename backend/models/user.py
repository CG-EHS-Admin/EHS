from sqlalchemy import Column, Integer, String, Boolean, DateTime
from backend.database.db import Base
from datetime import datetime

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True, nullable=False)  # Add username
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    role = Column(String, default="Technician")  # Add role
    is_active = Column(Boolean, default=True)  # Add is_active
    created_at = Column(DateTime, default=datetime.utcnow)  # Add created_at
