"""
Main application entry point for EHS Electronic Journal
"""
from fastapi import FastAPI, Request, Depends, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from pathlib import Path
import uvicorn
import os
import importlib
import sys

# Import database models
from backend.database import engine, Base, get_db
from backend.models import user, chemical_inventory, reagents, standards, equipment, maintenance

# Import route modules - Modified to handle missing modules gracefully
from backend.routes import auth, dashboard

# List of optional route modules to import if available
optional_routes = {
    "chemical": None,
    "reagent": None, 
    "standard": None,
    "equipment": None,
    "maintenance": None,
    "analytics": None,
    "waste": None,
}

# Try to import optional modules
for module_name in optional_routes:
    try:
        module = importlib.import_module(f"backend.routes.{module_name}")
        optional_routes[module_name] = module
    except ImportError:
        print(f"Warning: Could not import optional module backend.routes.{module_name}")

# Create tables in the database
Base.metadata.create_all(bind=engine)

# Set up FastAPI application
app = FastAPI(
    title="EHS Electronic Journal",
    description="Electronic Laboratory Journal for Environmental Hazards Services",
    version="1.0.0",
    docs_url="/api/docs",
    redoc_url="/api/redoc",
    openapi_url="/api/openapi.json"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Adjust for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Set up templates and static files
PROJECT_ROOT = Path(__file__).parent.parent
templates = Jinja2Templates(directory=str(PROJECT_ROOT / "frontend" / "templates"))
app.mount("/static", StaticFiles(directory=str(PROJECT_ROOT / "frontend" / "static")), name="static")

# Include routers that we know exist
app.include_router(auth.router, prefix="/auth", tags=["Authentication"])
app.include_router(dashboard.router, prefix="/dashboard", tags=["Dashboard"])

# Include optional routers if they were successfully imported
route_prefixes = {
    "chemical": "/chemicals",
    "reagent": "/reagents", 
    "standard": "/standards",
    "equipment": "/equipment",
    "maintenance": "/maintenance",
    "analytics": "/analytics",
    "waste": "/waste",
}

route_tags = {
    "chemical": ["Chemical Inventory"],
    "reagent": ["Reagents"],
    "standard": ["Standards"],
    "equipment": ["Equipment"],
    "maintenance": ["Maintenance"],
    "analytics": ["Analytics"],
    "waste": ["Waste Management"],
}

for module_name, module in optional_routes.items():
    if module is not None and hasattr(module, "router"):
        app.include_router(
            module.router, 
            prefix=route_prefixes.get(module_name, f"/{module_name}"), 
            tags=route_tags.get(module_name, [module_name.capitalize()])
        )

# Root route - redirect to dashboard
@app.get("/", response_class=HTMLResponse)
async def root(request: Request):
    """Redirect to dashboard"""
    from fastapi.responses import RedirectResponse
    return RedirectResponse(url="/dashboard")

# Health check endpoint
@app.get("/api/health", tags=["Health"])
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "version": "1.0.0"}

# Error handlers
@app.exception_handler(404)
async def not_found_handler(request: Request, exc: HTTPException):
    """Custom 404 page"""
    return templates.TemplateResponse(
        "errors/404.html", {"request": request}, status_code=404
    )

@app.exception_handler(500)
async def server_error_handler(request: Request, exc: HTTPException):
    """Custom 500 page"""
    return templates.TemplateResponse(
        "errors/500.html", {"request": request}, status_code=500
    )

if __name__ == "__main__":
    uvicorn.run("backend.main:app", host="0.0.0.0", port=8000, reload=True)
