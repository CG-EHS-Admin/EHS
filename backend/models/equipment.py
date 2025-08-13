from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean, ForeignKey, UniqueConstraint, Numeric, func
from sqlalchemy.orm import relationship
from backend.database import Base

# Equipment Table
class Equipment(Base):
    __tablename__ = "equipment"
    __table_args__ = (UniqueConstraint("serial_number", name="uq_equipment_serial_number"),)

    # Primary key
    id = Column(Integer, primary_key=True, index=True)

    # Equipment identification
    equipment_name = Column(String(255), nullable=False, index=True)
    model_number = Column(String(100), nullable=True)
    serial_number = Column(String(100), nullable=True, unique=True)
    manufacturer = Column(String(255), nullable=True)

    # Equipment details
    equipment_type = Column(String(100), nullable=False)  # Balance, pH meter, Conductivity meter, etc.
    location = Column(String(255), nullable=True)
    purchase_date = Column(DateTime, nullable=True)
    warranty_expiration = Column(DateTime, nullable=True)

    # Calibration tracking
    calibration_frequency = Column(Integer, nullable=True)  # days between calibrations
    last_calibration = Column(DateTime, nullable=True)
    next_calibration_due = Column(DateTime, nullable=True)
    calibration_status = Column(String(50), default="unknown")  # current, overdue, due_soon

    # Service information
    service_provider = Column(String(255), nullable=True)
    service_contact = Column(String(255), nullable=True)
    last_service_date = Column(DateTime, nullable=True)
    next_service_due = Column(DateTime, nullable=True)

    # Status and notes
    is_active = Column(Boolean, default=True)
    is_in_service = Column(Boolean, default=True)
    notes = Column(Text, nullable=True)

    # Tracking
    responsible_user = Column(Integer, ForeignKey("users.id"), nullable=True)

    # Timestamps
    created_at = Column(DateTime, server_default=func.now(), nullable=False)
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now(), nullable=False)

    # Relationships
    responsible = relationship("User", foreign_keys=[responsible_user])

    def __repr__(self):
        return f"<Equipment(id={self.id}, name='{self.equipment_name}', type='{self.equipment_type}')>"

    def to_dict(self):
        """Convert to dictionary for JSON serialization"""
        return {
            "id": self.id,
            "equipment_name": self.equipment_name,
            "model_number": self.model_number,
            "serial_number": self.serial_number,
            "manufacturer": self.manufacturer,
            "equipment_type": self.equipment_type,
            "location": self.location,
            "purchase_date": self.purchase_date.isoformat() if self.purchase_date else None,
            "warranty_expiration": self.warranty_expiration.isoformat() if self.warranty_expiration else None,
            "calibration_frequency": self.calibration_frequency,
            "last_calibration": self.last_calibration.isoformat() if self.last_calibration else None,
            "next_calibration_due": self.next_calibration_due.isoformat() if self.next_calibration_due else None,
            "calibration_status": self.calibration_status,
            "service_provider": self.service_provider,
            "service_contact": self.service_contact,
            "last_service_date": self.last_service_date.isoformat() if self.last_service_date else None,
            "next_service_due": self.next_service_due.isoformat() if self.next_service_due else None,
            "is_active": self.is_active,
            "is_in_service": self.is_in_service,
            "notes": self.notes,
            "responsible_user": self.responsible_user,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None
        }

# Pipette Log Table
class PipetteLog(Base):
    """Pipette calibration and maintenance tracking"""
    __tablename__ = "pipette_log"
    __table_args__ = (UniqueConstraint("pipette_id", name="uq_pipette_log_pipette_id"),)

    # Primary key
    id = Column(Integer, primary_key=True, index=True)

    # Pipette identification
    pipette_id = Column(String(100), nullable=False, index=True)  # Lab-assigned ID
    manufacturer = Column(String(255), nullable=True)
    model = Column(String(100), nullable=True)
    serial_number = Column(String(100), nullable=True)

    # Pipette specifications
    min_volume = Column(Numeric(8, 3), nullable=True)  # µL
    max_volume = Column(Numeric(8, 3), nullable=True)  # µL
    pipette_type = Column(String(50), nullable=False)  # Fixed, Variable, Multi-channel

    # Calibration details
    calibration_date = Column(DateTime, nullable=False)
    calibration_passed = Column(Boolean, nullable=False)
    service_required = Column(Boolean, default=False)
    next_calibration_due = Column(DateTime, nullable=True)

    # Status and notes
    is_active = Column(Boolean, default=True)
    is_in_service = Column(Boolean, default=True)
    notes = Column(Text, nullable=True)

    # Tracking
    calibrated_by = Column(Integer, ForeignKey("users.id"), nullable=False)

    # Timestamps
    created_at = Column(DateTime, server_default=func.now(), nullable=False)
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now(), nullable=False)

    # Relationships
    calibrator = relationship("User", foreign_keys=[calibrated_by])

    def to_dict(self):
        return {
            "id": self.id,
            "pipette_id": self.pipette_id,
            "manufacturer": self.manufacturer,
            "model": self.model,
            "serial_number": self.serial_number,
            "min_volume": float(self.min_volume) if self.min_volume else None,
            "max_volume": float(self.max_volume) if self.max_volume else None,
            "pipette_type": self.pipette_type,
            "calibration_date": self.calibration_date.isoformat() if self.calibration_date else None,
            "calibration_passed": self.calibration_passed,
            "service_required": self.service_required,
            "next_calibration_due": self.next_calibration_due.isoformat() if self.next_calibration_due else None,
            "is_active": self.is_active,
            "is_in_service": self.is_in_service,
            "notes": self.notes,
            "calibrated_by": self.calibrated_by,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None
        }

# Balance Log Table
class BalanceLog(Base):
    __tablename__ = "balance_log"
    __table_args__ = (UniqueConstraint("balance_name", name="uq_balance_log_balance_name"),)

    # Primary key
    id = Column(Integer, primary_key=True)

    # Balance identification
    balance_name = Column(String(100), nullable=False, unique=True)
    manufacturer = Column(String(255))
    model = Column(String(100))
    serial_number = Column(String(100))

    # Balance specifications
    min_weight = Column(Numeric(8, 3))
    max_weight = Column(Numeric(8, 3))

    # Calibration and status
    calibration_date = Column(DateTime, nullable=False)
    calibration_passed = Column(Boolean, nullable=False)
    service_required = Column(Boolean)
    next_calibration_due = Column(DateTime)
    is_active = Column(Boolean, nullable=False)
    is_in_service = Column(Boolean, nullable=False)
    notes = Column(Text)

    # Timestamps
    created_at = Column(DateTime, nullable=False, server_default=func.now())
    updated_at = Column(DateTime, nullable=False, server_default=func.now(), onupdate=func.now())

# Water Conductivity Log Table
class WaterConductivityLog(Base):
    __tablename__ = "Water_Conductivity_Log"

    # Primary key
    id = Column(Integer, primary_key=True)

    # Test details
    date = Column(DateTime, nullable=False)
    access_point = Column(Integer, nullable=False)
    meter_id = Column(String(10), nullable=False)
    conductivity = Column(Numeric, nullable=False)
    acceptable = Column(Boolean, nullable=False)
    initials = Column(String(4), ForeignKey("users.id"), nullable=False)
    comments = Column(String(100))