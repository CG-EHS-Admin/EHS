from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from backend.database import get_db
from backend.models.dashboard_reminders import DashboardReminder
from pydantic import BaseModel

router = APIRouter()

class DashboardReminderCreate(BaseModel):
    title: str
    description: str = None
    reminder_type: str
    due_date: str
    is_completed: bool = False
    priority: str = "medium"
    status: str = "active"
    created_by: int
    assigned_to: int = None
    department_id: int = None

@router.get("/dashboard-reminders", response_model=List[dict])
def list_reminders(db: Session = Depends(get_db)):
    return [r.to_dict() for r in db.query(DashboardReminder).all()]

@router.get("/dashboard-reminders/{reminder_id}", response_model=dict)
def get_reminder(reminder_id: int, db: Session = Depends(get_db)):
    r = db.query(DashboardReminder).get(reminder_id)
    if not r:
        raise HTTPException(status_code=404, detail="Reminder not found")
    return r.to_dict()

@router.post("/dashboard-reminders", response_model=dict, status_code=status.HTTP_201_CREATED)
def create_reminder(reminder: DashboardReminderCreate, db: Session = Depends(get_db)):
    r = DashboardReminder(**reminder.dict())
    db.add(r)
    db.commit()
    db.refresh(r)
    return r.to_dict()

@router.put("/dashboard-reminders/{reminder_id}", response_model=dict)
def update_reminder(reminder_id: int, reminder: DashboardReminderCreate, db: Session = Depends(get_db)):
    r = db.query(DashboardReminder).get(reminder_id)
    if not r:
        raise HTTPException(status_code=404, detail="Reminder not found")
    for k, v in reminder.dict().items():
        setattr(r, k, v)
    db.commit()
    return r.to_dict()

@router.delete("/dashboard-reminders/{reminder_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_reminder(reminder_id: int, db: Session = Depends(get_db)):
    r = db.query(DashboardReminder).get(reminder_id)
    if not r:
        raise HTTPException(status_code=404, detail="Reminder not found")
    db.delete(r)
    db.commit()