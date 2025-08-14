"""
Analytics models for dashboard graphs, presets, and configuration
"""

from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean, ForeignKey, Numeric
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import ENUM
from backend.database import Base

# ENUM: Graph types for saved presets
graph_type_enum = ENUM(
    # Plotly Graph Types
    'line', 'scatter', 'bar', 'histogram', 'box', 'heatmap', 'pie', 'bubble', 'area',
    'violin', 'funnel', 'candlestick', 'contour', 'surface', '3d_scatter', '3d_surface',
    'table', 'choropleth', 'sunburst', 'treemap',

    # TradingView Graph Types
    'heikin_ashi', 'renko', 'session_volume',

    # Matplotlib Graph Types
    'stem', 'step', 'polar', 'errorbar',

    name='graph_type_enum',
    create_type=False
)

plot_reason_enum = ENUM(
    'trend', 'distribution', 'comparison', 'anomaly', 'reporting',
    name='plot_reason_enum',
    create_type=False
)

# ENUM: Rendering engines
render_engine_enum = ENUM(
    'plotly', 'matplotlib', 'tradingview',
    name='render_engine_enum',
    create_type=False
)

# ENUM: Waste phase classification
waste_phase_enum = ENUM(
    'solid', 'liquid', 'gas', 'mixed',
    name='waste_phase_enum',
    create_type=False
)

# ────────────────────────────────────────────────────────────────
# GraphPreset model matches "graph_presets" table
class GraphPreset(Base):
    __tablename__ = "graph_presets"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)

    graph_type = Column(graph_type_enum, nullable=False)
    render_engine = Column(render_engine_enum, nullable=False, default='plotly')

    x_axis_field = Column(String(100), nullable=False)
    y_axis_field = Column(String(100), nullable=False)
    data_source = Column(String(100), nullable=False)
    config = Column(Text, nullable=True)

    plot_reason = Column(String(100), nullable=True)  # e.g., 'trend', 'distribution'
    plot_triggered = Column(Boolean, default=False)

    created_by = Column(Integer, ForeignKey("users.id"), nullable=False)
    is_public = Column(Boolean, default=False)
    created_at = Column(DateTime, server_default=func.now(), nullable=False)
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now(), nullable=False)

    creator = relationship("User", foreign_keys=[created_by])

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "graph_type": self.graph_type,
            "render_engine": self.render_engine,
            "x_axis_field": self.x_axis_field,
            "y_axis_field": self.y_axis_field,
            "data_source": self.data_source,
            "config": self.config,
            "plot_reason": self.plot_reason,
            "plot_triggered": self.plot_triggered,
            "created_by": self.created_by,
            "is_public": self.is_public,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None
        }

# ────────────────────────────────────────────────────────────────
# DashboardReminder model matches "dashboard_reminders" table
class DashboardReminder(Base):
    __tablename__ = "dashboard_reminders"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    reminder_type = Column(String(50), nullable=False)
    due_date = Column(DateTime, nullable=False)
    is_completed = Column(Boolean, default=False)
    priority = Column(String(20), default="medium")
    status = Column(String(50), default="active")
    created_by = Column(Integer, ForeignKey("users.id"), nullable=False)
    assigned_to = Column(Integer, ForeignKey("users.id"), nullable=True)
    department_id = Column(Integer, ForeignKey("departments.id"), nullable=True)

    created_at = Column(DateTime, server_default=func.now(), nullable=False)
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now(), nullable=False)
    completed_at = Column(DateTime, nullable=True)

    creator = relationship("User", foreign_keys=[created_by])
    assignee = relationship("User", foreign_keys=[assigned_to])
    department = relationship("Department", foreign_keys=[department_id])

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "reminder_type": self.reminder_type,
            "due_date": self.due_date.isoformat() if self.due_date else None,
            "is_completed": self.is_completed,
            "priority": self.priority,
            "status": self.status,
            "created_by": self.created_by,
            "assigned_to": self.assigned_to,
            "department_id": self.department_id,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
            "completed_at": self.completed_at.isoformat() if self.completed_at else None
        }

# ────────────────────────────────────────────────────────────────
# DepartmentNote model matches "department_notes" table
class DepartmentNote(Base):
    __tablename__ = "department_notes"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    content = Column(Text, nullable=False)
    note_type = Column(String(50), default="general")
    is_pinned = Column(Boolean, default=False)
    is_public = Column(Boolean, default=True)
    department = Column(String(100), nullable=True)
    created_by = Column(Integer, ForeignKey("users.id"), nullable=False)

    created_at = Column(DateTime, server_default=func.now(), nullable=False)
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now(), nullable=False)

    creator = relationship("User", foreign_keys=[created_by])

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "content": self.content,
            "note_type": self.note_type,
            "is_pinned": self.is_pinned,
            "is_public": self.is_public,
            "department": self.department,
            "created_by": self.created_by,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None
        }

# ────────────────────────────────────────────────────────────────
# WasteBox model matches "waste_boxes" table
class WasteBox(Base):
    __tablename__ = "waste_boxes"

    id = Column(Integer, primary_key=True, index=True)
    box_id = Column(String(100), unique=True, nullable=False, index=True)
    box_type = Column(String(100), nullable=True)
    size = Column(String(50), nullable=True)
    location = Column(String(100), nullable=False)

    waste_items = relationship("WasteItem", back_populates="waste_box")

    def to_dict(self):
        return {
            "id": self.id,
            "box_id": self.box_id,
            "box_type": self.box_type,
            "size": self.size,
            "location": self.location
        }

# ────────────────────────────────────────────────────────────────
# WasteItem model matches "waste_items" table
class WasteItem(Base):
    __tablename__ = "waste_items"

    id = Column(Integer, primary_key=True, index=True)
    item_name = Column(String(255), nullable=False)
    description = Column(String(255), nullable=True)
    phase = Column(waste_phase_enum, nullable=True)
    quantity = Column(String(100), nullable=True)

    explosive = Column(Boolean, nullable=True)
    flammable = Column(Boolean, nullable=True)
    oxidising = Column(Boolean, nullable=True)
    corrosive = Column(Boolean, nullable=True)
    toxicity = Column(Boolean, nullable=True)
    environment = Column(Boolean, nullable=True)
    hazard = Column(Boolean, nullable=True)
    health = Column(Boolean, nullable=True)
    pressure = Column(Boolean, nullable=True)

    waste_box_id = Column(Integer, ForeignKey("waste_boxes.id"), nullable=False)
    waste_box = relationship("WasteBox", back_populates="waste_items")

    def to_dict(self):
        return {
            "id": self.id,
            "item_name": self.item_name,
            "description": self.description,
            "phase": self.phase,
            "quantity": self.quantity,
            "explosive": self.explosive,
            "flammable": self.flammable,
            "oxidising": self.oxidising,
            "corrosive": self.corrosive,
            "toxicity": self.toxicity,
            "environment": self.environment,
            "hazard": self.hazard,
            "health": self.health,
            "pressure": self.pressure,
            "waste_box_id": self.waste_box_id
        }
class PbLcsWipe(Base):
    __tablename__ = "pb_lcs_wipe"

    id = Column(Integer, primary_key=True, index=True)
    date = Column(DateTime, nullable=False)
    prefix = Column(String(100), nullable=False)
    lcs_ehs_id = Column(String(100), nullable=False)
    balance_id = Column(Integer, ForeignKey("balance_log.id"), nullable=False)
    prepared_by = Column(Integer, ForeignKey("users.id"), nullable=False)
    crm_ehs_id = Column(String(100), nullable=False)
    concentration = Column(String(100), nullable=False)
    expiration = Column(String(50), nullable=False)
    weight = Column(Numeric(8, 4), nullable=False)
    printed = Column(Boolean, nullable=True)
    printed_by = Column(Integer, ForeignKey("users.id"), nullable=False)

    # Relationships
    balance = relationship("BalanceLog", foreign_keys=[balance_id])
    preparer = relationship("User", foreign_keys=[prepared_by])
    printer = relationship("User", foreign_keys=[printed_by])

    def to_dict(self):
        return {
            "id": self.id,
            "date": self.date.isoformat() if self.date else None,
            "prefix": self.prefix,
            "lcs_ehs_id": self.lcs_ehs_id,
            "balance_id": self.balance_id,
            "prepared_by": self.prepared_by,
            "crm_ehs_id": self.crm_ehs_id,
            "concentration": self.concentration,
            "expiration": self.expiration,
            "weight": float(self.weight) if self.weight is not None else None,
            "printed": self.printed,
            "printed_by": self.printed_by
        }
class PlotRequest(Base):
    __tablename__ = "plot_requests"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    plot_reason = Column(plot_reason_enum, nullable=False)
    plot_engine = Column(graph_type_enum, nullable=False)

    # Optional: Add fields for axes, filters, etc.
    x_axis_field = Column(String(100), nullable=True)
    y_axis_field = Column(String(100), nullable=True)
    data_source = Column(String(100), nullable=True)
    config = Column(Text, nullable=True)

    created_at = Column(DateTime, server_default=func.now(), nullable=False)
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now(), nullable=False)

    creator = relationship("User", foreign_keys=[user_id])

    def to_dict(self):
        return {
            "id": self.id,
            "user_id": self.user_id,
            "plot_reason": self.plot_reason,
            "plot_engine": self.plot_engine,
            "x_axis_field": self.x_axis_field,
            "y_axis_field": self.y_axis_field,
            "data_source": self.data_source,
            "config": self.config,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None
        }