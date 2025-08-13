from sqlalchemy import Column, Integer, String, DateTime, Numeric, ForeignKey, UniqueConstraint
from backend.database import Base

class ICPOESHNO3ICVHistory(Base):
    __tablename__ = "icpoes_hno3_icv_history"
    __table_args__ = (UniqueConstraint("icv_id", name="uq_icpoes_hno3_icv_icv_id"), )
    id = Column(Integer, primary_key=True)
    prefix = Column(String(5), nullable=False)
    icv_id = Column(String(255), nullable=False, unique=True)
    stock_conc = Column(Integer, nullable=False)
    stock_exp_date = Column(DateTime, nullable=False)
    hno3_ehs_id = Column(String(255), nullable=False)
    stock_vol_used = Column(Integer, nullable=False)
    final_vol = Column(Integer, nullable=False)
    final_conc = Column(Integer, nullable=False)
    pipette_id = Column(Integer, ForeignKey("Pipette_Id.pipette_id"), nullable=False)
    prepared_by = Column(Integer, ForeignKey("users.id"), nullable=False)