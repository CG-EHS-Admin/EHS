from sqlalchemy import Column, Integer, String, Float, Text, ForeignKey, DateTime, Boolean
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from backend.database.db import Base

class Maintenance(Base):
    __tablename__ = "maintenance"

    id = Column(Integer, primary_key=True, index=True)
    equipment_id = Column(Integer, ForeignKey("equipment.id"), nullable=False)
    maintenance_type = Column(String(100))
    description = Column(Text)
    performed_by = Column(String(255))
    date_performed = Column(DateTime, nullable=False)
    next_maintenance_date = Column(DateTime)
    status = Column(String(50))
    parts_replaced = Column(Text)
    cost = Column(Float)
    documentation_link = Column(String(255))
    notes = Column(Text)
    
    user_id = Column(Integer, ForeignKey("users.id"))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    user = relationship("User", back_populates="maintenance_records")
    equipment = relationship("Equipment", back_populates="maintenance_records")