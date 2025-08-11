from sqlalchemy import Column, Integer, String, ForeignKey
from backend.database.db import Base

class Standard(Base):
    __tablename__ = "standards"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    details = Column(String, nullable=True)
    user_id = Column(Integer, ForeignKey("users.id"))