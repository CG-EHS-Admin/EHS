from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean, ForeignKey, func
from sqlalchemy.dialects.postgresql import ENUM
from backend.database import Base

reminder_priority_enum = ENUM(
    'low', 'medium', 'high', 'critical',
    name='reminder_priority_enum',
    create_type=False  # Assume type already created in migration
)

reminder_status_enum = ENUM(
    'active', 'pending', 'completed', 'archived',
    name='reminder_status_enum',
    create_type=False
)

class DashboardReminder(Base):
    __tablename__ = "dashboard_reminders"

    id = Column(Integer, primary_key=True)
    title = Column(String(255), nullable=False)
    description = Column(Text)
    reminder_type = Column(String(50), nullable=False)
    due_date = Column(DateTime, nullable=False)
    is_completed = Column(Boolean, default=False)
    priority = Column(reminder_priority_enum, default='medium')
    status = Column(reminder_status_enum, default='active')
    created_by = Column(Integer, ForeignKey("users.id"), nullable=False)
    assigned_to = Column(Integer, ForeignKey("users.id"))
    department_id = Column(Integer, ForeignKey("departments.id"))
    created_at = Column(DateTime, nullable=False, server_default=func.now())
    updated_at = Column(DateTime, nullable=False, server_default=func.now(), onupdate=func.now())
    completed_at = Column(DateTime)