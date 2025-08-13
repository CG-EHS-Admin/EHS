from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean, ForeignKey, UniqueConstraint, func
from backend.database import Base

class BalanceLogHistory(Base):
    __tablename__ = "balance_log_history"
    __table_args__ = (
        UniqueConstraint("balance_name", name="uq_balance_log_history_balance_name"),
    )

    id = Column(Integer, primary_key=True)
    balance_name = Column(String(100), nullable=False, unique=True)
    manufacturer = Column(String(255))
    model = Column(String(100))
    serial_number = Column(String(100))
    min_weight = Column(Numeric(8, 3))
    max_weight = Column(Numeric(8, 3))
    calibration_date = Column(DateTime, nullable=False)
    calibration_passed = Column(Boolean, nullable=False)
    service_required = Column(Boolean)
    next_calibration_due = Column(DateTime)
    is_active = Column(Boolean, nullable=False)
    is_in_service = Column(Boolean, nullable=False)
    notes = Column(Text)
    created_at = Column(DateTime, nullable=False, server_default=func.now())
    updated_at = Column(DateTime, nullable=False, server_default=func.now(), onupdate=func.now())