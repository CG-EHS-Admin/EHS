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

# Import database models
from backend.database import engine, Base, get_db
from backend.models import user, chemical_inventory, reagents, standards, equipment, maintenance

# Import route modules
from backend.routes import auth, dashboard, chemical, reagent, standard, equipment, maintenance, analytics, waste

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

# Include routers
app.include_router(auth.router, prefix="/auth", tags=["Authentication"])
app.include_router(dashboard.router, prefix="/dashboard", tags=["Dashboard"])
app.include_router(chemical.router, prefix="/chemicals", tags=["Chemical Inventory"])
app.include_router(reagent.router, prefix="/reagents", tags=["Reagents"])
app.include_router(standard.router, prefix="/standards", tags=["Standards"])
app.include_router(equipment.router, prefix="/equipment", tags=["Equipment"])
app.include_router(maintenance.router, prefix="/maintenance", tags=["Maintenance"])
app.include_router(analytics.router, prefix="/analytics", tags=["Analytics"])
app.include_router(waste.router, prefix="/waste", tags=["Waste Management"])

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
