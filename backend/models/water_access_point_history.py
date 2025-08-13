from sqlalchemy import Column, Integer, String, Boolean
from backend.database import Base

class WaterAccessPointHistory(Base):
    __tablename__ = "Water_access_point_history"

    id = Column(Integer, primary_key=True)
    access_point = Column(String(255))
    is_active = Column(Boolean)