from sqlalchemy import Column, Integer, String, DateTime, Numeric, Boolean, ForeignKey
from backend.database import Base

class PbLcsWipeHistory(Base):
    __tablename__ = "pb_lcs_wipe_history"

    id = Column(Integer, primary_key=True)
    date = Column(DateTime, nullable=False)
    prefix = Column(String(100), nullable=False)
    lcs_ehs_id = Column(String(100), nullable=False)
    balance_id = Column(Integer, ForeignKey("balance_log.id"), nullable=False)
    prepared_by = Column(Integer, ForeignKey("users.id"), nullable=False)
    crm_ehs_id = Column(String(100), nullable=False)
    concentration = Column(String(100), nullable=False)
    expiration = Column(String(50), nullable=False)
    weight = Column(Numeric(8, 4), nullable=False)
    printed = Column(Boolean)
    printed_by = Column(Integer, ForeignKey("users.id"), nullable=False)