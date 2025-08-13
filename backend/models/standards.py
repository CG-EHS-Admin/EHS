from sqlalchemy import (
    Column, Integer, String, DateTime, Boolean, Text, Numeric,
    ForeignKey, func
)
from backend.database import Base

# Shared standards fields
def standards_common_fields(cls):
    cls.prefix = Column(String(10), nullable=False)
    cls.ehs_id = Column(String(255), nullable=False, unique=True)
    cls.parent_inventory_id = Column(Integer, ForeignKey("chemical_inventory_log.id"))
    cls.parent_ehs_id = Column(String(255), nullable=False)
    cls.parent_exp_date = Column(DateTime, nullable=False)
    cls.parent_concentration = Column(String(100), nullable=False)
    cls.diluent_ehs_id = Column(String(100), nullable=False)
    cls.stock_vol = Column(Numeric, nullable=False)
    cls.units = Column(String(5), nullable=False)
    cls.final_vol = Column(Numeric, nullable=False)
    cls.final_concentration = Column(Numeric, nullable=False)
    cls.pipette_id = Column(Integer, ForeignKey("pipette_log.id"), nullable=False)
    cls.is_active = Column(Boolean)
    cls.notes = Column(Text)
    cls.prepared_by = Column(Integer, ForeignKey("users.id"), nullable=False)
    cls.expiration = Column(DateTime, nullable=False)
    cls.created_at = Column(DateTime, server_default=func.now())
    cls.updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
    return cls

# MM Standards
@standards_common_fields
class MMStandards(Base):
    __tablename__ = "mm_standards"
    id = Column(Integer, primary_key=True)

@standards_common_fields
class MMStandardsHistory(Base):
    __tablename__ = "mm_standards_history"
    id = Column(Integer, primary_key=True)

# FlameAA Standards
class FlameAAStandards(Base):
    __tablename__ = "flameaa_standards"
    id = Column(Integer, primary_key=True)
    station = Column(Integer, ForeignKey("flameaa_stations.id"), nullable=False)
    prefix = Column(String(255), nullable=False)
    ehs_id = Column(String(255), nullable=False, unique=True)
    parent_inventory_id = Column(Integer, ForeignKey("chemical_inventory_log.id"))
    parent_ehs_id = Column(String(255), nullable=False)
    parent_exp_date = Column(DateTime, nullable=False)
    parent_concentration = Column(String(100), nullable=False)
    hno3_25_ehs_id = Column(String(100), nullable=False)
    stock_vol = Column(Numeric, nullable=False)
    units = Column(String(5), nullable=False)
    final_vol = Column(Numeric, nullable=False)
    final_concentration = Column(Numeric, nullable=False)
    pipette_id = Column(Integer, ForeignKey("pipette_log.id"), nullable=False)
    is_active = Column(Boolean)
    notes = Column(Text)
    prepared_by = Column(Integer, ForeignKey("users.id"), nullable=False)
    expiration = Column(DateTime, nullable=False)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())

class FlameAAStandardsHistory(Base):
    __tablename__ = "flameaa_standards_history"
    id = Column(Integer, primary_key=True)
    station = Column(Integer, ForeignKey("flameaa_stations.id"), nullable=False)
    prefix = Column(String(255), nullable=False)
    ehs_id = Column(String(255), nullable=False, unique=True)
    parent_inventory_id = Column(Integer, ForeignKey("chemical_inventory_log.id"))
    parent_ehs_id = Column(String(255), nullable=False)
    parent_exp_date = Column(DateTime, nullable=False)
    parent_concentration = Column(String(100), nullable=False)
    hno3_25_ehs_id = Column(String(100), nullable=False)
    stock_vol = Column(Numeric, nullable=False)
    units = Column(String(5), nullable=False)
    final_vol = Column(Numeric, nullable=False)
    final_concentration = Column(Numeric, nullable=False)
    pipette_id = Column(Integer, ForeignKey("pipette_log.id"), nullable=False)
    is_active = Column(Boolean)
    notes = Column(Text)
    prepared_by = Column(Integer, ForeignKey("users.id"), nullable=False)
    expiration = Column(DateTime, nullable=False)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())

# Mercury Standards
@standards_common_fields
class MercuryStandardsPrepLog(Base):
    __tablename__ = "Mercury_Standards_Prep_Log"
    id = Column(Integer, primary_key=True)

@standards_common_fields
class MercuryStandardsPrepLogHistory(Base):
    __tablename__ = "Mercury_Standards_Prep_Log_history"
    id = Column(Integer, primary_key=True)