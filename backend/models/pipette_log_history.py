from sqlalchemy import Column, Integer, String, DateTime, Boolean, Text, Numeric, ForeignKey, UniqueConstraint, func
from backend.database import Base

class PipetteLogHistory(Base):
    __tablename__ = "pipette_log_history"
    __table_args__ = (
        UniqueConstraint("pipette_id", name="uq_pipette_log_history_pipette_id"),
    )

    id = Column(Integer, primary_key=True)
    pipette_id = Column(String(100), nullable=False, unique=True)
    description = Column(String(255))
    manufacturer = Column(String(255))
    model = Column(String(100))
    serial_number = Column(String(100))
    min_volume = Column(Numeric(8, 3))
    max_volume = Column(Numeric(8, 3))
    pipette_type = Column(String(50), nullable=False)
    calibration_date = Column(DateTime, nullable=False)
    calibration_passed = Column(Boolean, nullable=False)
    service_required = Column(Boolean)
    next_calibration_due = Column(DateTime)
    is_active = Column(Boolean, nullable=False)
    is_in_service = Column(Boolean, nullable=False)
    notes = Column(Text)
    calibrated_by = Column(Integer, ForeignKey("users.id"), nullable=False)
    created_at = Column(DateTime, nullable=False, server_default=func.now())
    updated_at = Column(DateTime, nullable=False, server_default=func.now(), onupdate=func.now())