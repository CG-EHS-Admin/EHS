from sqlalchemy import Column, Integer, String, DateTime, Numeric, ForeignKey
from backend.database import Base

class ICPOESTCLPICVHistory(Base):
    __tablename__ = "icpoes_tclp_icv_history"
    id = Column(Integer, primary_key=True)
    prep_date = Column(DateTime, nullable=False)
    icv_id = Column(String(255), nullable=False)
    stock_conc = Column(Numeric, nullable=False)
    stock_exp_date = Column(DateTime, nullable=False)
    tclp_mix_ehs_id = Column(String(255), nullable=False)
    stock_vol_used = Column(Numeric, nullable=False)
    final_vol = Column(Numeric, nullable=False)
    final_conc = Column(Numeric, nullable=False)
    pipette_id = Column(Integer, ForeignKey("Pipette_Id.pipette_id"), nullable=False)
    prepared_by = Column(Integer, ForeignKey("users.id"), nullable=False)