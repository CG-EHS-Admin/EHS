from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean, ForeignKey, func
from backend.database import Base

class DashboardReminderHistory(Base):
    __tablename__ = "dashboard_reminders_history"

    id = Column(Integer, primary_key=True)
    title = Column(String(255), nullable=False)
    description = Column(Text)
    reminder_type = Column(String(50), nullable=False)
    due_date = Column(DateTime, nullable=False)
    is_completed = Column(Boolean, default=False)
    priority = Column(String(20), default="medium")
    status = Column(String(50), default="active")
    created_by = Column(Integer, ForeignKey("users.id"), nullable=False)
    assigned_to = Column(Integer, ForeignKey("users.id"))
    department_id = Column(Integer, ForeignKey("departments.id"))
    created_at = Column(DateTime, nullable=False, server_default=func.now())
    updated_at = Column(DateTime, nullable=False, server_default=func.now(), onupdate=func.now())
    completed_at = Column(DateTime)