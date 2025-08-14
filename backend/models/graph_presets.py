from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean, ForeignKey, func
from sqlalchemy.dialects.postgresql import ENUM
from backend.database import Base

# Match your SQL ENUM exactly
graph_type_enum = ENUM(
    # Plotly Graph Types
    'line', 'scatter', 'bar', 'histogram', 'box', 'heatmap', 'pie', 'bubble', 'area',
    'violin', 'funnel', 'candlestick', 'contour', 'surface', '3d_scatter', '3d_surface',
    'table', 'choropleth', 'sunburst', 'treemap',

    # TradingView Graph Types
    'heikin_ashi', 'renko', 'session_volume',

    # Matplotlib Types
    'stem', 'step', 'polar', 'errorbar',

    name='graph_type_enum',
    create_type=False  # Set to True only when initializing the DB
)

# Optional: ENUM for rendering engine
render_engine_enum = ENUM(
    'plotly',
    'matplotlib',
    'tradingview',
    name='render_engine_enum',
    create_type=False
)

class GraphPreset(Base):
    __tablename__ = "graph_presets"

    id = Column(Integer, primary_key=True)
    name = Column(String(255), nullable=False)
    description = Column(Text)

    graph_type = Column(graph_type_enum, nullable=False)
    render_engine = Column(render_engine_enum, nullable=False, default='plotly')

    x_axis_field = Column(String(100), nullable=False)
    y_axis_field = Column(String(100), nullable=False)
    data_source = Column(String(100), nullable=False)
    config = Column(Text)

    # User-driven plotting metadata
    plot_reason = Column(String(100))  # e.g., 'trend', 'distribution', 'comparison'
    plot_triggered = Column(Boolean, default=False)

    created_by = Column(Integer, ForeignKey("users.id"), nullable=False)
    is_public = Column(Boolean, default=False)
    created_at = Column(DateTime, nullable=False, server_default=func.now())
    updated_at = Column(DateTime, nullable=False, server_default=func.now(), onupdate=func.now())