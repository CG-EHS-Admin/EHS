from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean, ForeignKey, func
from backend.database import Base

class GraphPresetHistory(Base):
    __tablename__ = "graph_presets_history"

    id = Column(Integer, primary_key=True)
    name = Column(String(255), nullable=False)
    description = Column(Text)
    graph_type = Column(String(50), nullable=False)
    x_axis_field = Column(String(100), nullable=False)
    y_axis_field = Column(String(100), nullable=False)
    data_source = Column(String(100), nullable=False)
    config = Column(Text)
    created_by = Column(Integer, ForeignKey("users.id"), nullable=False)
    is_public = Column(Boolean, default=False)
    created_at = Column(DateTime, nullable=False, server_default=func.now())
    updated_at = Column(DateTime, nullable=False, server_default=func.now(), onupdate=func.now())