from sqlalchemy import Column, Integer, String, DateTime, Boolean, Text, Numeric, ForeignKey, func, UniqueConstraint
from backend.database import Base

class TCLPReagentsHistory(Base):
    __tablename__ = "tclp_reagents_history"
    __table_args__ = (
        UniqueConstraint("ehs_id", name="uq_tclp_reagents_history_ehs_id"),
    )

    id = Column(Integer, primary_key=True)
    prefix = Column(String(5), nullable=False)
    ehs_id = Column(String(20), nullable=False, unique=True)
    description = Column(String(255), nullable=False)
    prep_date = Column(DateTime, nullable=False)
    expiration_date = Column(DateTime, nullable=False)
    prepared_by = Column(Integer, ForeignKey("users.id"), nullable=False)
    notes = Column(Text)
    parent_chemical_name_1 = Column(String(255), nullable=False)
    parent_chemical_name_2 = Column(String(255))
    parent_chemical_name_3 = Column(String(255))
    parent_chemical_name_4 = Column(String(255))
    parent_chemical_name_5 = Column(String(255))
    parent_chemical_name_6 = Column(String(255))
    parent_ehs_id_1 = Column(String(100), nullable=False)
    parent_ehs_id_2 = Column(String(100))
    parent_ehs_id_3 = Column(String(100))
    parent_ehs_id_4 = Column(String(100))
    parent_ehs_id_5 = Column(String(100))
    parent_ehs_id_6 = Column(String(100))
    diluent = Column(String(255))
    diluent_ehs_id = Column(String(255))
    final_volume = Column(Numeric, nullable=False)
    balance_id = Column(Integer, ForeignKey("balance_log.id"))
    pipette_id = Column(Integer, ForeignKey("pipette_log.id"))
    ph = Column(Numeric)
    other = Column(Text)
    is_active = Column(Boolean)
    created_at = Column(DateTime, nullable=False, server_default=func.now())
    updated_at = Column(DateTime, nullable=False, server_default=func.now(), onupdate=func.now())