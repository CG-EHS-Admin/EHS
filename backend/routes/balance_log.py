from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from backend.database import get_db
from backend.models.balance_log import BalanceLog
from pydantic import BaseModel

router = APIRouter()

class BalanceLogCreate(BaseModel):
    balance_name: str
    manufacturer: str = None
    model: str = None
    serial_number: str = None
    min_weight: float = None
    max_weight: float = None
    calibration_date: str
    calibration_passed: bool
    service_required: bool = None
    next_calibration_due: str = None
    is_active: bool
    is_in_service: bool
    notes: str = None

@router.get("/balance-log", response_model=List[dict])
def list_balances(db: Session = Depends(get_db)):
    return [b.to_dict() for b in db.query(BalanceLog).all()]

@router.get("/balance-log/{balance_id}", response_model=dict)
def get_balance(balance_id: int, db: Session = Depends(get_db)):
    balance = db.query(BalanceLog).get(balance_id)
    if not balance:
        raise HTTPException(status_code=404, detail="Balance not found")
    return balance.to_dict()

@router.post("/balance-log", response_model=dict, status_code=status.HTTP_201_CREATED)
def create_balance(balance: BalanceLogCreate, db: Session = Depends(get_db)):
    b = BalanceLog(**balance.dict())
    db.add(b)
    db.commit()
    db.refresh(b)
    return b.to_dict()

@router.put("/balance-log/{balance_id}", response_model=dict)
def update_balance(balance_id: int, balance: BalanceLogCreate, db: Session = Depends(get_db)):
    b = db.query(BalanceLog).get(balance_id)
    if not b:
        raise HTTPException(status_code=404, detail="Balance not found")
    for k, v in balance.dict().items():
        setattr(b, k, v)
    db.commit()
    return b.to_dict()

@router.delete("/balance-log/{balance_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_balance(balance_id: int, db: Session = Depends(get_db)):
    b = db.query(BalanceLog).get(balance_id)
    if not b:
        raise HTTPException(status_code=404, detail="Balance not found")
    db.delete(b)
    db.commit()