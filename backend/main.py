from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.middleware.cors import CORSMiddleware
from backend.routes import plot_requests

import os

from backend.routes import (
    auth, analytics, chemical_inventory_log, dashboard_reminders,
    department_notes, departments, equipment, flameaa_standards, flameaa_stations,
    graph_presets, icp_oes_maintenance, icpoes_hno3_icv, icpoes_tclp_icv,
    mercury_reagents_log, mercury_standards_prep_log, mm_reagents, mm_standards,
    pb_lcs_wipe, pb_reagents, tclp_reagents, users, waste_boxes,
    waste_items, maintenance  # ✅ Newly added
)
from backend.utils.timezone_utils import get_est_time

app = FastAPI()

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include all routers
app.include_router(auth.router)
app.include_router(analytics.router)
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
app.include_router(tclp_reagents.router)
app.include_router(users.router)
app.include_router(waste_boxes.router)
app.include_router(waste_items.router)
app.include_router(maintenance.router)
app.include_router(plot_requests.router)


# Health check endpoint
@app.get("/health")
def health():
    return {"status": "ok"}

# Static files and templates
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

# Optional root endpoint
# @app.get("/")
# def read_root(request: Request):
#     est_time = get_est_time()
#     return templates.TemplateResponse("index.html", {"request": request, "time": est_time})

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("backend.main:app", host="0.0.0.0", port=8000, reload=False)