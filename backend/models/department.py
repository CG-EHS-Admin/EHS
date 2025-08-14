from sqlalchemy import Column, Integer, String, Text, DateTime, UniqueConstraint, func
from sqlalchemy.dialects.postgresql import ENUM
from backend.database import Base

department_type_enum = ENUM(
    'research', 'admin', 'clinical', 'support', 'other',
    name='department_type_enum',
    create_type=False  # Set to True in migration script
)

class Department(Base):
    __tablename__ = "departments"
    __table_args__ = (
        UniqueConstraint("code", name="uq_departments_code"),
    )

    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    code = Column(String(20), nullable=False, unique=True)
    description = Column(Text)
    department_type = Column(department_type_enum, nullable=False, default='other')
    manager_name = Column(String(255))
    manager_email = Column(String(255))
    phone = Column(String(20))
    created_at = Column(DateTime, nullable=False, server_default=func.now())
    updated_at = Column(DateTime, nullable=False, server_default=func.now(), onupdate=func.now())