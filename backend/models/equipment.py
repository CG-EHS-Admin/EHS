from sqlalchemy import Column, Integer, String, Float, Text, ForeignKey, DateTime, Boolean
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from backend.database.db import Base

class Equipment(Base):
    __tablename__ = "equipment"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False, index=True)
    model = Column(String(255))
    serial_number = Column(String(100))
    manufacturer = Column(String(255))
    location = Column(String(255))
    purchase_date = Column(DateTime)
    warranty_expiration = Column(DateTime)
    calibration_due_date = Column(DateTime)
    status = Column(String(50))
    manual_link = Column(String(255))
    notes = Column(Text)
    
    user_id = Column(Integer, ForeignKey("users.id"))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    user = relationship("User", back_populates="equipment")
    maintenance_records = relationship("Maintenance", back_populates="equipment")