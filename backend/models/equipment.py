from sqlalchemy import Column, Integer, String, DateTime, Boolean, ForeignKey, Text, Numeric, func
from backend.database import Base

# Equipment Log
class Equipment(Base):
    __tablename__ = "equipment"
    id = Column(Integer, primary_key=True)
    name = Column(String(255), nullable=False)
    serial_number = Column(String(255), nullable=False, unique=True)
    location = Column(String(255))
    status = Column(String(50))
    notes = Column(Text)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())

# Pipette Log
class PipetteLog(Base):
    __tablename__ = "pipette_log"
    id = Column(Integer, primary_key=True)
    pipette_id = Column(String(255), nullable=False, unique=True)
    calibration_date = Column(DateTime, nullable=False)
    calibrated_by = Column(Integer, ForeignKey("users.id"), nullable=False)
    notes = Column(Text)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())

# Balance Log
class BalanceLog(Base):
    __tablename__ = "balance_log"
    id = Column(Integer, primary_key=True)
    balance_id = Column(String(255), nullable=False, unique=True)
    calibration_date = Column(DateTime, nullable=False)
    calibrated_by = Column(Integer, ForeignKey("users.id"), nullable=False)
    notes = Column(Text)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())

# Water Conductivity Tests
class WaterConductivityTests(Base):
    __tablename__ = "water_conductivity_tests"
    id = Column(Integer, primary_key=True)
    test_date = Column(DateTime, nullable=False)
    location = Column(String(255), nullable=False)
    conductivity = Column(Numeric, nullable=False)
    units = Column(String(10), nullable=False)
    tested_by = Column(Integer, ForeignKey("users.id"), nullable=False)
    notes = Column(Text)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())

# Water Access Point
class WaterAccessPoint(Base):
    __tablename__ = "water_access_point"
    id = Column(Integer, primary_key=True)
    location = Column(String(255), nullable=False)
    description = Column(Text)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())