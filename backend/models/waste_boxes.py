from sqlalchemy import Column, Integer, String
from backend.database import Base

class WasteBox(Base):
    __tablename__ = "waste_boxes"

    id = Column(Integer, primary_key=True)
    box_id = Column(String(100), nullable=False, unique=True)
    box_type = Column(String(100))
    size = Column(String(50))
    location = Column(String(100), nullable=False)