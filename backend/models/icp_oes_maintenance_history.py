from sqlalchemy import Column, Integer, DateTime, Boolean, String, ForeignKey
from backend.database import Base

class ICPOESMaintenanceHistory(Base):
    __tablename__ = "icp_oes_maintenance_history"

    id = Column(Integer, primary_key=True)
    date = Column(DateTime, nullable=False)
    icp_peripump = Column(Boolean)
    icp_peripump_lot_white = Column(String(255))
    icp_peripump_lot_blue = Column(String(255))
    torch = Column(Boolean)
    cone = Column(Boolean)
    rinse_peripump = Column(Boolean)
    rinse_peripump_lot = Column(String(255))
    detector = Column(Boolean)
    wavecal = Column(Boolean)
    rinse_container = Column(Boolean)
    other = Column(String(255))
    serviced_by = Column(Integer, ForeignKey("users.id"), nullable=False)