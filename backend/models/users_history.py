from sqlalchemy import Column, Integer, String, Boolean, DateTime, func
from backend.database import Base

class UsersHistory(Base):
    __tablename__ = "users_history"

    id = Column(Integer, primary_key=True)
    username = Column(String(50), nullable=False)
    email = Column(String(255), nullable=False)
    full_name = Column(String(255), nullable=False)
    hashed_password = Column(String(255), nullable=False)
    role = Column(String(9), nullable=False)
    is_active = Column(Boolean)
    is_verified = Column(Boolean)
    created_at = Column(DateTime, nullable=False, server_default=func.now())
    updated_at = Column(DateTime, nullable=False, server_default=func.now(), onupdate=func.now())
    last_login = Column(DateTime)
    department = Column(String(100))
    phone = Column(String(20))
    extension = Column(String(10))