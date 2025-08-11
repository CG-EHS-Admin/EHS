from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import List, Dict, Any

from backend.database.db import get_db
from backend.models.chemical import Chemical
from backend.models.reagent import Reagent
from backend.models.standard import Standard
from backend.models.equipment import Equipment
from backend.models.maintenance import Maintenance
from backend.models.waste import Waste
from backend.auth.auth_handler import get_current_user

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
    """Get summary statistics for laboratory data"""
    # Count of items by category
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

@router.get("/equipment-maintenance")
def get_equipment_maintenance_stats(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Get statistics on equipment maintenance"""
    # Join equipment and maintenance to get maintenance counts by equipment
    result = db.query(
        Equipment.name,
        func.count(Maintenance.id).label('maintenance_count')
    ).outerjoin(
        Maintenance, Equipment.id == Maintenance.equipment_id
    ).group_by(
        Equipment.id
    ).all()
    
    return [{"equipment_name": name, "maintenance_count": count} for name, count in result]

@router.get("/chemical-usage")
def get_chemical_usage_stats(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Get statistics on chemical usage"""
    # This is a simplified example - you would need to adapt this based on your actual model fields
    # For example, if you track chemical usage in experiments or reactions
    chemicals = db.query(Chemical).all()
    
    # Just returning a basic list for now - customize based on your actual tracking needs
    return [{"name": chem.name, "id": chem.id} for chem in chemicals]

@router.get("/waste-summary")
def get_waste_summary(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Get summary of waste generation"""
    # Get waste by category
    waste_by_category = db.query(
        Waste.category,
        func.sum(Waste.amount).label('total_amount')
    ).group_by(
        Waste.category
    ).all()
    
    return [{"category": category, "total_amount": float(amount)} for category, amount in waste_by_category]