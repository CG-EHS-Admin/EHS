from sqlalchemy import Column, Integer, String, Boolean
from backend.database import Base

class FlameAAStationsHistory(Base):
    __tablename__ = "flameaa_stations_history"
    id = Column(Integer, primary_key=True)
    station = Column(String(255), nullable=False)
    is_active = Column(Boolean, nullable=False)