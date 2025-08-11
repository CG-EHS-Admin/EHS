from sqlalchemy import Column, Integer, String, Float, Text, ForeignKey, DateTime, Boolean
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from backend.database.db import Base

class Reagent(Base):
    __tablename__ = "reagents"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False, index=True)
    catalog_number = Column(String(100))
    supplier = Column(String(255))
    lot_number = Column(String(100))
    purity = Column(Float)
    concentration = Column(Float)
    concentration_unit = Column(String(50))
    storage_location = Column(String(255))
    storage_conditions = Column(String(100))
    hazard_classification = Column(String(100))
    sds_link = Column(String(255))
    quantity = Column(Float)
    unit = Column(String(50))
    preparation_date = Column(DateTime)
    expiration_date = Column(DateTime)
    notes = Column(Text)
    
    user_id = Column(Integer, ForeignKey("users.id"))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    user = relationship("User", back_populates="reagents")