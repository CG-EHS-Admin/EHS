from sqlalchemy import Column, Integer, String, ForeignKey
from backend.database.db import Base

class Equipment(Base):
    __tablename__ = "equipment"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    serial_number = Column(String, nullable=True)
    user_id = Column(Integer, ForeignKey("users.id"))