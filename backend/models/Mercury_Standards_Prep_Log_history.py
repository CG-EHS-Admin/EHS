from sqlalchemy import Column, Integer, String, DateTime, Numeric, Boolean, Text, ForeignKey, func, UniqueConstraint
from backend.database import Base

class MercuryStandardsPrepLogHistory(Base):
    __tablename__ = "Mercury_Standards_Prep_Log_history"
    __table_args__ = (
        UniqueConstraint("ehs_id", name="uq_mercury_standards_prep_log_history_ehs_id"),
    )

    id = Column(Integer, primary_key=True)
    prefix = Column(String(10), nullable=False)
    ehs_id = Column(String(255), nullable=False, unique=True)
    parent_inventory_id = Column(Integer, ForeignKey("chemical_inventory_log.id"))
    parent_ehs_id = Column(String(255), nullable=False)
    parent_exp_date = Column(DateTime, nullable=False)
    parent_concentration = Column(String(100), nullable=False)
    diluent_ehs_id = Column(String(100), nullable=False)
    stock_vol = Column(Numeric, nullable=False)
    units = Column(String(5), nullable=False)
    final_vol = Column(Numeric, nullable=False)
    final_concentration = Column(Numeric, nullable=False)
    pipette_id = Column(Integer, ForeignKey("pipette_log.id"), nullable=False)
    is_active = Column(Boolean)
    notes = Column(Text)
    prepared_by = Column(Integer, ForeignKey("users.id"), nullable=False)
    expiration = Column(DateTime, nullable=False)
    created_at = Column(DateTime, nullable=False, server_default=func.now())
    updated_at = Column(DateTime, nullable=False, server_default=func.now(), onupdate=func.now())