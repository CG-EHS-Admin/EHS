from sqlalchemy import Column, Integer, String, Float, Text, ForeignKey, DateTime, Boolean
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from backend.database.db import Base

class Chemical(Base):
    __tablename__ = "chemicals"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False, index=True)
    cas_number = Column(String(50), index=True)
    molecular_formula = Column(String(100))
    molecular_weight = Column(Float)
    purity = Column(Float)
    storage_location = Column(String(255))
    hazard_classification = Column(String(100))
    sds_link = Column(String(255))
    quantity = Column(Float)
    unit = Column(String(50))
    supplier = Column(String(255))
    lot_number = Column(String(100))
    purchase_date = Column(DateTime)
    expiration_date = Column(DateTime)
    notes = Column(Text)
    
    user_id = Column(Integer, ForeignKey("users.id"))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    user = relationship("User", back_populates="chemicals")