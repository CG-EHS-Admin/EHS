from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from backend.database import Base

class WasteItemHistory(Base):
    __tablename__ = "waste_items_history"

    id = Column(Integer, primary_key=True)
    item_name = Column(String(255), nullable=False)
    description = Column(String(255))
    phase = Column(String(100))
    quantity = Column(String(100))
    explosive = Column(Boolean)
    flammable = Column(Boolean)
    oxidising = Column(Boolean)
    corrosive = Column(Boolean)
    toxicity = Column(Boolean)
    environment = Column(Boolean)
    hazard = Column(Boolean)
    health = Column(Boolean)
    pressure = Column(Boolean)
    waste_box_id = Column(Integer, ForeignKey("waste_boxes.id"), nullable=False)