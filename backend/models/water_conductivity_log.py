from sqlalchemy import Column, Integer, String, DateTime, Boolean, Numeric, ForeignKey
from backend.database import Base

class WaterConductivityLog(Base):
    __tablename__ = "Water_Conductivity_Log"

    id = Column(Integer, primary_key=True)
    date = Column(DateTime, nullable=False)
    access_point = Column(Integer, nullable=False)
    meter_id = Column(String(10), nullable=False)
    conductivity = Column(Numeric, nullable=False)
    acceptable = Column(Boolean, nullable=False)
    initials = Column(String(4), ForeignKey("users.id"), nullable=False)
    comments = Column(String(100))