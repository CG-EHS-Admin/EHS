from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.middleware.cors import CORSMiddleware
import os

from backend.routes import (
    auth, analytics, balance_log, chemical_inventory_log, dashboard_reminders,
    department_notes, departments, equipment, flameaa_standards, flameaa_stations,
    graph_presets, icp_oes_maintenance, icpoes_hno3_icv, icpoes_tclp_icv,
    mercury_reagents_log, mercury_standards_prep_log, mm_reagents, mm_standards,
    pb_lcs_wipe, pb_reagents, pipette_log, tclp_reagents, users, waste_boxes,
    waste_items, water_access_point, water_conductivity_log
)
from backend.utils.timezone_utils import get_est_time

app = FastAPI()

# CORS configuration
# If you want to allow credentials, you cannot use ["*"] for allow_origins.
# Use explicit origins, e.g., ["http://localhost:3000"]
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For credentials, set this to your frontend's URL
    allow_credentials=False,  # Set True ONLY if allow_origins is NOT ["*"]
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include all routers
app.include_router(auth.router)
app.include_router(analytics.router)
app.include_router(balance_log.router)
app.include_router(chemical_inventory_log.router)
app.include_router(dashboard_reminders.router)
app.include_router(department_notes.router)
app.include_router(departments.router)
app.include_router(equipment.router)
app.include_router(flameaa_standards.router)
app.include_router(flameaa_stations.router)
app.include_router(graph_presets.router)
app.include_router(icp_oes_maintenance.router)
app.include_router(icpoes_hno3_icv.router)
app.include_router(icpoes_tclp_icv.router)
app.include_router(mercury_reagents_log.router)
app.include_router(mercury_standards_prep_log.router)
app.include_router(mm_reagents.router)
app.include_router(mm_standards.router)
app.include_router(pb_lcs_wipe.router)
app.include_router(pb_reagents.router)
app.include_router(pipette_log.router)
app.include_router(tclp_reagents.router)
app.include_router(users.router)
app.include_router(waste_boxes.router)
app.include_router(waste_items.router)
app.include_router(water_access_point.router)
app.include_router(water_conductivity_log.router)

# Health check endpoint
@app.get("/health")
def health():
    return {"status": "ok"}

# Static files and templates (check for directory existence)
static_dir = "frontend/static"
templates_dir = "frontend/templates"
if os.path.isdir(static_dir):
    app.mount("/static", StaticFiles(directory=static_dir), name="static")
else:
    print(f"Warning: {static_dir} does not exist. Static files not mounted.")

if os.path.isdir(templates_dir):
    templates = Jinja2Templates(directory=templates_dir)
else:
    templates = None
    print(f"Warning: {templates_dir} does not exist. Templates not set up.")

# Optionally, you can uncomment and use this for your root endpoint
# @app.get("/")
# def read_root(request: Request):
#     est_time = get_est_time()
#     return templates.TemplateResponse("index.html", {"request": request, "time": est_time})
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("backend.main:app", host="0.0.0.0", port=8000, reload=False)
