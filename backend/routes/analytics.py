"""
Analytics dashboard routes for customizable graphs and data visualization
"""

from fastapi import APIRouter, Request, Depends, HTTPException
from fastapi.responses import HTMLResponse, StreamingResponse
from sqlalchemy.orm import Session
from sqlalchemy import func, and_, or_, desc
from datetime import datetime
from typing import List, Optional, Dict, Any
import pandas as pd
import plotly.express as px
import io
import openpyxl
from openpyxl.styles import Font, PatternFill

from backend.database import get_db
from backend.auth.jwt_handler import get_optional_user
from backend.models.analytics import (
    GraphPreset, DashboardReminder, DepartmentNote, WasteBox, WasteItem, PbLcsWipe
)
from backend.models.equipment import Equipment, PipetteLog, BalanceLog, WaterConductivityLog
from pathlib import Path
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel

PROJECT_ROOT = Path(__file__).parent.parent.parent.parent
templates = Jinja2Templates(directory=str(PROJECT_ROOT / "frontend" / "templates"))

router = APIRouter()

# Pydantic models for API
class GraphPresetCreate(BaseModel):
    name: str
    description: Optional[str] = None
    graph_type: str
    x_axis_field: str
    y_axis_field: str
    data_source: str
    config: Optional[Dict[str, Any]] = None
    is_public: bool = False

@router.get("/analytics", response_class=HTMLResponse)
async def analytics_dashboard(
    request: Request,
    db: Session = Depends(get_db)
):
    """Analytics dashboard page with customizable graphs"""
    current_user = await get_optional_user(request, db)
    user_presets = []
    public_presets = []
    if current_user:
        user_presets = db.query(GraphPreset).filter(
            GraphPreset.created_by == current_user.id
        ).all()
        public_presets = db.query(GraphPreset).filter(
            and_(GraphPreset.is_public == True, GraphPreset.created_by != current_user.id)
        ).limit(10).all()
    else:
        public_presets = db.query(GraphPreset).filter(
            GraphPreset.is_public == True
        ).limit(10).all()
    data_sources = get_available_data_sources()
    context = {
        "request": request,
        "title": "Analytics Dashboard - EHS Electronic Journal",
        "current_user": current_user,
        "user_presets": [preset.to_dict() for preset in user_presets],
        "public_presets": [preset.to_dict() for preset in public_presets],
        "data_sources": data_sources,
    }
    return templates.TemplateResponse("analytics/dashboard.html", context)

@router.get("/api/analytics/data-sources")
async def get_data_sources():
    """Get available data sources and their fields"""
    return get_available_data_sources()

@router.get("/api/analytics/graph-data")
async def get_graph_data(
    data_source: str,
    x_field: str,
    y_field: str,
    graph_type: str = "line",
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """Get data for graph based on source and field selections"""
    try:
        data = await fetch_graph_data(db, data_source, x_field, y_field, limit)
        graph_html = create_graph(data, x_field, y_field, graph_type, data_source)
        return {
            "success": True,
            "graph_html": graph_html,
            "data_points": len(data),
            "x_field": x_field,
            "y_field": y_field,
            "data_source": data_source
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/api/analytics/presets")
async def create_graph_preset(
    preset: GraphPresetCreate,
    request: Request,
    db: Session = Depends(get_db)
):
    """Create a new graph preset"""
    current_user = await get_optional_user(request, db)
    if not current_user:
        raise HTTPException(status_code=401, detail="Authentication required")
    db_preset = GraphPreset(
        name=preset.name,
        description=preset.description,
        graph_type=preset.graph_type,
        x_axis_field=preset.x_axis_field,
        y_axis_field=preset.y_axis_field,
        data_source=preset.data_source,
        config=preset.config,
        is_public=preset.is_public,
        created_by=current_user.id
    )
    db.add(db_preset)
    db.commit()
    db.refresh(db_preset)
    return {"success": True, "preset": db_preset.to_dict()}

@router.get("/api/analytics/presets")
async def get_graph_presets(
    request: Request,
    db: Session = Depends(get_db)
):
    """Get user's graph presets"""
    current_user = await get_optional_user(request, db)
    if current_user:
        user_presets = db.query(GraphPreset).filter(
            GraphPreset.created_by == current_user.id
        ).all()
        public_presets = db.query(GraphPreset).filter(
            and_(GraphPreset.is_public == True, GraphPreset.created_by != current_user.id)
        ).all()
    else:
        user_presets = []
        public_presets = db.query(GraphPreset).filter(
            GraphPreset.is_public == True
        ).all()
    return {
        "user_presets": [preset.to_dict() for preset in user_presets],
        "public_presets": [preset.to_dict() for preset in public_presets]
    }

@router.delete("/api/analytics/presets/{preset_id}")
async def delete_graph_preset(
    preset_id: int,
    request: Request,
    db: Session = Depends(get_db)
):
    """Delete a graph preset"""
    current_user = await get_optional_user(request, db)
    if not current_user:
        raise HTTPException(status_code=401, detail="Authentication required")
    preset = db.query(GraphPreset).filter(
        and_(GraphPreset.id == preset_id, GraphPreset.created_by == current_user.id)
    ).first()
    if not preset:
        raise HTTPException(status_code=404, detail="Preset not found")
    db.delete(preset)
    db.commit()
    return {"success": True}

def get_available_data_sources():
    """Get available data sources and their fields for graph creation"""
    return {
        "equipment": {
            "name": "Equipment",
            "fields": {
                "equipment_name": "Equipment Name",
                "model_number": "Model Number",
                "serial_number": "Serial Number",
                "manufacturer": "Manufacturer",
                "equipment_type": "Equipment Type",
                "location": "Location",
                "purchase_date": "Purchase Date",
                "warranty_expiration": "Warranty Expiration",
                "calibration_frequency": "Calibration Frequency",
                "last_calibration": "Last Calibration",
                "next_calibration_due": "Next Calibration Due",
                "calibration_status": "Calibration Status",
                "is_active": "Is Active",
                "is_in_service": "Is In Service",
                "created_at": "Created At",
                "updated_at": "Updated At"
            }
        },
        "pipette_log": {
            "name": "Pipette Log",
            "fields": {
                "pipette_id": "Pipette ID",
                "manufacturer": "Manufacturer",
                "model": "Model",
                "serial_number": "Serial Number",
                "min_volume": "Min Volume",
                "max_volume": "Max Volume",
                "pipette_type": "Pipette Type",
                "calibration_date": "Calibration Date",
                "calibration_passed": "Calibration Passed",
                "service_required": "Service Required",
                "next_calibration_due": "Next Calibration Due",
                "is_active": "Is Active",
                "is_in_service": "Is In Service",
                "created_at": "Created At",
                "updated_at": "Updated At"
            }
        },
        "balance_log": {
            "name": "Balance Log",
            "fields": {
                "balance_name": "Balance Name",
                "manufacturer": "Manufacturer",
                "model": "Model",
                "serial_number": "Serial Number",
                "min_weight": "Min Weight",
                "max_weight": "Max Weight",
                "calibration_date": "Calibration Date",
                "calibration_passed": "Calibration Passed",
                "service_required": "Service Required",
                "next_calibration_due": "Next Calibration Due",
                "is_active": "Is Active",
                "is_in_service": "Is In Service",
                "created_at": "Created At",
                "updated_at": "Updated At"
            }
        },
        "water_conductivity_log": {
            "name": "Water Conductivity Log",
            "fields": {
                "date": "Date",
                "access_point": "Access Point",
                "meter_id": "Meter ID",
                "conductivity": "Conductivity",
                "acceptable": "Acceptable",
                "initials": "Initials",
                "comments": "Comments"
            }
        },
        "pb_lcs_wipe": {
            "name": "Pb LCS Wipe",
            "fields": {
                "date": "Date",
                "prefix": "Prefix",
                "lcs_ehs_id": "LCS EHS ID",
                "balance_id": "Balance ID",
                "prepared_by": "Prepared By",
                "crm_ehs_id": "CRM EHS ID",
                "concentration": "Concentration",
                "expiration": "Expiration",
                "weight": "Weight",
                "printed": "Printed",
                "printed_by": "Printed By"
            }
        }
    }

async def fetch_graph_data(db: Session, data_source: str, x_field: str, y_field: str, limit: int = 100):
    """Fetch data from database based on source and field selections"""
    model_map = {
        "equipment": Equipment,
        "pipette_log": PipetteLog,
        "balance_log": BalanceLog,
        "water_conductivity_log": WaterConductivityLog,
        "pb_lcs_wipe": PbLcsWipe
    }
    model = model_map.get(data_source)
    if not model:
        raise ValueError(f"Unsupported data source: {data_source}")
    query = db.query(model)
    records = query.order_by(desc(getattr(model, x_field, "id"))).limit(limit).all()
    data = []
    for record in records:
        x_val = getattr(record, x_field, None)
        y_val = getattr(record, y_field, None)
        if x_val is not None and y_val is not None:
            if isinstance(x_val, datetime):
                x_val = x_val.isoformat()
            if isinstance(y_val, datetime):
                y_val = y_val.isoformat()
            data.append({x_field: x_val, y_field: y_val})
    return data

def create_graph(data, x_field, y_field, graph_type, data_source):
    """Create Plotly graph HTML"""
    if not data:
        return "<div>No data available for selected fields</div>"
    df = pd.DataFrame(data)
    if graph_type == "line":
        fig = px.line(df, x=x_field, y=y_field, title=f"{data_source.title()}: {y_field} vs {x_field}")
        fig.update_traces(line=dict(color='#1a73e8', width=2))
    elif graph_type == "bar":
        fig = px.bar(df, x=x_field, y=y_field, title=f"{data_source.title()}: {y_field} vs {x_field}")
        fig.update_traces(marker_color='#4285f4')
    elif graph_type == "area":
        fig = px.area(df, x=x_field, y=y_field, title=f"{data_source.title()}: {y_field} vs {x_field}")
        fig.update_traces(fill='tonexty', fillcolor='rgba(26,115,232,0.3)')
    elif graph_type == "scatter":
        fig = px.scatter(df, x=x_field, y=y_field, title=f"{data_source.title()}: {y_field} vs {x_field}")
        fig.update_traces(marker=dict(color='#ea4335', size=8))
    else:
        fig = px.line(df, x=x_field, y=y_field, title=f"{data_source.title()}: {y_field} vs {x_field}")
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(color='white', family='Arial, sans-serif'),
        title=dict(font=dict(size=16, color='#1a73e8')),
        xaxis=dict(gridcolor='rgba(255,255,255,0.1)', showgrid=True),
        yaxis=dict(gridcolor='rgba(255,255,255,0.1)', showgrid=True),
        height=400
    )
    graph_html = fig.to_html(include_plotlyjs='cdn', div_id=f"graph-{data_source}")
    return graph_html