from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean, ForeignKey, UniqueConstraint, func
from sqlalchemy.dialects.postgresql import ENUM
from backend.database import Base

unit_enum = ENUM(
    'µL', 'mL', 'L',
    'g', 'mg', 'µg',
    'ppm', 'ppb',
    'C', 'F',
    name='unit_enum',
    create_type=False
)

class ChemicalInventoryLog(Base):
    __tablename__ = "chemical_inventory_log"
    __table_args__ = (
        UniqueConstraint("ehs_id", name="uq_chemical_inventory_log_ehs_id"),
    )

    id = Column(Integer, primary_key=True)
    prefix = Column(String(5), nullable=False)
    ehs_id = Column(String(20), nullable=False, unique=True)
    description = Column(String(255), nullable=False)
    brand = Column(String(100))
    cat_number = Column(String(100))
    lot_number = Column(String(50))
    concentration = Column(String(100), nullable=False)
    unit = Column(unit_enum, nullable=False)
    amount = Column(String(255), nullable=False)
    expiration = Column(String(50), nullable=False)
    received_date = Column(DateTime, nullable=False)
    received_by = Column(Integer, ForeignKey("users.id"))
    coa = Column(Boolean)
    opened_date = Column(DateTime)
    opened_by = Column(Integer, ForeignKey("users.id"))
    ehs_expiration = Column(DateTime)
    notes = Column(Text)
    created_by = Column(Integer, ForeignKey("users.id"), nullable=False)
    created_at = Column(DateTime, nullable=False, server_default=func.now())
    updated_at = Column(DateTime, nullable=False, server_default=func.now(), onupdate=func.now())