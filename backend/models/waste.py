from sqlalchemy import Column, Integer, String, ForeignKey
from backend.database.db import Base

class Waste(Base):
    __tablename__ = "waste"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    category = Column(String, nullable=True)
    user_id = Column(Integer, ForeignKey("users.id"))