from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import os

# Import dependencies for database initialization
from backend.database.db import engine, Base, SessionLocal, get_db
from sqlalchemy.orm import Session

# Import auth handler
from backend.auth.auth_handler import get_current_user

# Import routes
from backend.routes import auth, dashboard, chemical, reagent, standard, equipment, maintenance, analytics, waste

# Create tables if they don't exist
Base.metadata.create_all(bind=engine)

# Initialize FastAPI app
app = FastAPI(title="EHS Electronic Journal", 
              description="An electronic lab notebook application for managing laboratory data",
              version="1.0.0")

# Configure CORS
origins = [
    "http://localhost",
    "http://localhost:3000",
    "http://localhost:8000",
    "https://ehs-electronic-journal.fly.dev",
    "*"  # In production, replace with specific origins
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router)
app.include_router(dashboard.router)
app.include_router(chemical.router)
app.include_router(reagent.router)
app.include_router(standard.router)
app.include_router(equipment.router)
app.include_router(maintenance.router)
app.include_router(analytics.router)
app.include_router(waste.router)

# Mount static files for frontend
frontend_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "frontend", "build")
if os.path.exists(frontend_path):
    app.mount("/", StaticFiles(directory=frontend_path, html=True), name="frontend")

@app.get("/api/health", tags=["health"])
def health_check():
    """Health check endpoint to verify API is running"""
    return {"status": "healthy", "version": "1.0.0"}

@app.get("/api/user/me", tags=["user"])
def get_current_user_info(current_user = Depends(get_current_user)):
    """Get information about the currently authenticated user"""
    return current_user

# Main entry point
if __name__ == "__main__":
    import uvicorn
    # Make sure to bind to 0.0.0.0 for Fly.io deployment
    uvicorn.run("backend.main:app", host="0.0.0.0", port=8000, reload=True)
