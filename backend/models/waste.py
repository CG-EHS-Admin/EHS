from sqlalchemy import Column, Integer, String, Float, Text, ForeignKey, DateTime, Boolean
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from backend.database.db import Base

class Waste(Base):
    __tablename__ = "waste"

    id = Column(Integer, primary_key=True, index=True)
    description = Column(String(255), nullable=False)
    category = Column(String(100), nullable=False, index=True)
    hazard_classification = Column(String(100))
    amount = Column(Float, nullable=False)
    unit = Column(String(50), nullable=False)
    container_type = Column(String(100))
    storage_location = Column(String(255))
    generation_date = Column(DateTime, nullable=False)
    disposal_date = Column(DateTime)
    disposal_method = Column(String(255))
    disposed_by = Column(String(255))
    notes = Column(Text)
    
    user_id = Column(Integer, ForeignKey("users.id"))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    user = relationship("User", back_populates="waste_records")