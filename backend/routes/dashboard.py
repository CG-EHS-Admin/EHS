"""
Dashboard routes
"""

from fastapi import APIRouter, Request, Depends
from fastapi.responses import HTMLResponse
from sqlalchemy.orm import Session
from sqlalchemy import func, and_
from datetime import datetime, timedelta

from backend.database import get_db
from backend.auth.jwt_handler import get_optional_user
from backend.models.chemical_inventory import ChemicalInventoryLog, ChemicalInventoryHistory
from backend.models.reagents import MMReagents, PbReagents, TCLPReagents
from backend.models.standards import MMStandards, FlameAAStandards  
from backend.models.equipment import Equipment, PipetteLog, WaterConductivityTests
from backend.models.maintenance import ICPOESMaintenanceLog, MaintenanceStatus

# Import templates from main.py setup
from pathlib import Path
from fastapi.templating import Jinja2Templates

PROJECT_ROOT = Path(__file__).parent.parent.parent
templates = Jinja2Templates(directory=str(PROJECT_ROOT / "frontend" / "templates"))

router = APIRouter()

@router.get("/", response_class=HTMLResponse)
async def dashboard(
    request: Request,
    db: Session = Depends(get_db)
):
    """Main dashboard page with comprehensive overview"""
    current_user = await get_optional_user(request, db)
    
    # Get dashboard statistics
    stats = await get_dashboard_statistics(db)
    recent_activity = await get_recent_activity(db)
    alerts = await get_system_alerts(db)
    
    context = {
        "request": request,
        "title": "Dashboard - EHS Electronic Journal",
        "current_user": current_user,
        "stats": stats,
        "recent_activity": recent_activity,
        "alerts": alerts,
        "current_time_est": datetime.now().strftime("%m/%d/%Y %I:%M %p")
    }
    
    return templates.TemplateResponse("dashboard/overview.html", context)

# Rest of your file remains unchanged...
