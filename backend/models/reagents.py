from sqlalchemy import (
    Column, Integer, String, DateTime, Boolean, Text, Numeric,
    ForeignKey, UniqueConstraint, func
)
from backend.database import Base

# Shared reagent fields
def reagent_common_fields(cls):
    cls.prefix = Column(String(5), nullable=False)
    cls.ehs_id = Column(String(20), nullable=False, unique=True)
    cls.description = Column(String(255), nullable=False)
    cls.prep_date = Column(DateTime, nullable=False)
    cls.expiration_date = Column(DateTime, nullable=False)
    cls.prepared_by = Column(Integer, ForeignKey("users.id"), nullable=False)
    cls.notes = Column(Text)
    for i in range(1, 7):
        setattr(cls, f"parent_chemical_name_{i}", Column(String(255), nullable=(i == 1)))
        setattr(cls, f"parent_ehs_id_{i}", Column(String(100), nullable=(i == 1)))
    cls.diluent = Column(String(255))
    cls.diluent_ehs_id = Column(String(255))
    cls.final_volume = Column(Numeric, nullable=False)
    cls.balance_id = Column(Integer, ForeignKey("balance_log.id"))
    cls.pipette_id = Column(Integer, ForeignKey("pipette_log.id"))
    cls.ph = Column(Numeric)
    cls.other = Column(Text)
    cls.is_active = Column(Boolean)
    cls.created_at = Column(DateTime, server_default=func.now())
    cls.updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
    return cls

# MM Reagents
@reagent_common_fields
class MMReagents(Base):
    __tablename__ = "mm_reagents"
    id = Column(Integer, primary_key=True)

@reagent_common_fields
class MMReagentsHistory(Base):
    __tablename__ = "mm_reagents_history"
    id = Column(Integer, primary_key=True)

# Pb Reagents
@reagent_common_fields
class PbReagents(Base):
    __tablename__ = "pb_reagents"
    id = Column(Integer, primary_key=True)

@reagent_common_fields
class PbReagentsHistory(Base):
    __tablename__ = "pb_reagents_history"
    id = Column(Integer, primary_key=True)

# TCLP Reagents
@reagent_common_fields
class TCLPReagents(Base):
    __tablename__ = "tclp_reagents"
    id = Column(Integer, primary_key=True)

@reagent_common_fields
class TCLPReagentsHistory(Base):
    __tablename__ = "tclp_reagents_history"
    id = Column(Integer, primary_key=True)

# Mercury Reagents
@reagent_common_fields
class MercuryReagentsLog(Base):
    __tablename__ = "Mercury_Reagents_Log"
    id = Column(Integer, primary_key=True)

@reagent_common_fields
class MercuryReagentsLogHistory(Base):
    __tablename__ = "Mercury_Reagents_Log_history"
    id = Column(Integer, primary_key=True)

# ICPOES HNO3 ICV
class ICPOESHNO3ICV(Base):
    __tablename__ = "ICPOES_HNO3_ICV"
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

class ICPOESHNO3ICVHistory(Base):
    __tablename__ = "ICPOES_HNO3_ICV_history"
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

# ICPOES TCLP ICV
class ICPOESTCLPICV(Base):
    __tablename__ = "ICPOES_TCLP_ICV"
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

class ICPOESTCLPICVHistory(Base):
    __tablename__ = "ICPOES_TCLP_ICV_history"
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