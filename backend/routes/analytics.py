from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func

from backend.database.db import get_db
from backend.models.chemical import Chemical
from backend.models.reagent import Reagent
from backend.models.standard import Standard
from backend.models.equipment import Equipment
from backend.models.maintenance import Maintenance
from backend.models.waste import Waste
from backend.auth.jwt_handler import get_current_user

router = APIRouter(
    prefix="/api/analytics",
    tags=["analytics"],
    responses={404: {"description": "Not found"}},
)

@router.get("/summary")
def get_summary_statistics(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    chemical_count = db.query(func.count(Chemical.id)).scalar()
    reagent_count = db.query(func.count(Reagent.id)).scalar()
    standard_count = db.query(func.count(Standard.id)).scalar()
    equipment_count = db.query(func.count(Equipment.id)).scalar()
    maintenance_count = db.query(func.count(Maintenance.id)).scalar()
    waste_count = db.query(func.count(Waste.id)).scalar()
    
    return {
        "chemicals": chemical_count,
        "reagents": reagent_count,
        "standards": standard_count,
        "equipment": equipment_count,
        "maintenance": maintenance_count,
        "waste": waste_count
    }
