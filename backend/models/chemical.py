from sqlalchemy import Column, Integer, String, ForeignKey
from backend.database.db import Base

class Chemical(Base):
    __tablename__ = "chemicals"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    formula = Column(String, nullable=True)
    cas_number = Column(String, nullable=True)
    user_id = Column(Integer, ForeignKey("users.id"))