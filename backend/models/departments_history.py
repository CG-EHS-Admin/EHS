from sqlalchemy import Column, Integer, String, Text, DateTime, UniqueConstraint, func
from backend.database import Base

class DepartmentHistory(Base):
    __tablename__ = "departments_history"
    __table_args__ = (
        UniqueConstraint("code", name="uq_departments_history_code"),
    )

    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    code = Column(String(20), nullable=False, unique=True)
    description = Column(Text)
    manager_name = Column(String(255))
    manager_email = Column(String(255))
    phone = Column(String(20))
    created_at = Column(DateTime, nullable=False, server_default=func.now())
    updated_at = Column(DateTime, nullable=False, server_default=func.now(), onupdate=func.now())