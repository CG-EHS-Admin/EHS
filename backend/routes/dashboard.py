from fastapi import APIRouter, Depends
from backend.auth.jwt_handler import get_current_user

router = APIRouter(
    prefix="/api/dashboard",
    tags=["dashboard"],
)

@router.get("/")
def dashboard_home(current_user=Depends(get_current_user)):
    return {"message": "Welcome to the EHS Electronic Journal dashboard!"}
