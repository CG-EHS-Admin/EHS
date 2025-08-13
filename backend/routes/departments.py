from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from backend.database import get_db
from backend.models.departments import Department
from pydantic import BaseModel

router = APIRouter()

class DepartmentCreate(BaseModel):
    name: str
    description: str = None

@router.get("/departments", response_model=List[dict])
def list_departments(db: Session = Depends(get_db)):
    return [d.to_dict() for d in db.query(Department).all()]

@router.get("/departments/{department_id}", response_model=dict)
def get_department(department_id: int, db: Session = Depends(get_db)):
    d = db.query(Department).get(department_id)
    if not d:
        raise HTTPException(status_code=404, detail="Department not found")
    return d.to_dict()

@router.post("/departments", response_model=dict, status_code=status.HTTP_201_CREATED)
def create_department(department: DepartmentCreate, db: Session = Depends(get_db)):
    d = Department(**department.dict())
    db.add(d)
    db.commit()
    db.refresh(d)
    return d.to_dict()

@router.put("/departments/{department_id}", response_model=dict)
def update_department(department_id: int, department: DepartmentCreate, db: Session = Depends(get_db)):
    d = db.query(Department).get(department_id)
    if not d:
        raise HTTPException(status_code=404, detail="Department not found")
    for k, v in department.dict().items():
        setattr(d, k, v)
    db.commit()
    return d.to_dict()

@router.delete("/departments/{department_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_department(department_id: int, db: Session = Depends(get_db)):
    d = db.query(Department).get(department_id)
    if not d:
        raise HTTPException(status_code=404, detail="Department not found")
    db.delete(d)
    db.commit()