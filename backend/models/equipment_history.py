from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean, ForeignKey, UniqueConstraint, func
from backend.database import Base

class EquipmentHistory(Base):
    __tablename__ = "equipment_history"
    __table_args__ = (
        UniqueConstraint("serial_number", name="uq_equipment_history_serial_number"),
    )

    id = Column(Integer, primary_key=True)
    equipment_name = Column(String(255), nullable=False)
    model_number = Column(String(100))
    serial_number = Column(String(100), unique=True)
    manufacturer = Column(String(255))
    equipment_type = Column(String(100), nullable=False)
    location = Column(String(255))
    purchase_date = Column(DateTime)
    warranty_expiration = Column(DateTime)
    calibration_frequency = Column(Integer)
    last_calibration = Column(DateTime)
    calibrated_by = Column(Integer, ForeignKey("users.id"))
    next_calibration_due = Column(DateTime)
    calibration_status = Column(String(50))
    service_provider = Column(String(255))
    service_contact = Column(String(255))
    last_service_date = Column(DateTime)
    next_service_due = Column(DateTime)
    is_active = Column(Boolean)
    is_in_service = Column(Boolean)
    notes = Column(Text)
    created_at = Column(DateTime, nullable=False, server_default=func.now())
    updated_at = Column(DateTime, nullable=False, server_default=func.now(), onupdate=func.now())