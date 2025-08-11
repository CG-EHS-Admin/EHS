from sqlalchemy import Column, Integer, String, Boolean, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from backend.database.db import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, index=True, nullable=False)
    full_name = Column(String(255))
    username = Column(String(50), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    role = Column(String(50), default="user")  # 'admin', 'user', etc.
    department = Column(String(100))
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    chemicals = relationship("Chemical", back_populates="user")
    reagents = relationship("Reagent", back_populates="user")
    standards = relationship("Standard", back_populates="user")
    equipment = relationship("Equipment", back_populates="user")
    maintenance_records = relationship("Maintenance", back_populates="user")
    waste_records = relationship("Waste", back_populates="user")