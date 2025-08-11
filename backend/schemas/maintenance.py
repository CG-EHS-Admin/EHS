from pydantic import BaseModel
from typing import Optional
from datetime import date

class MaintenanceBase(BaseModel):
    equipment_id: int
    date: date
    description: Optional[str] = None

class MaintenanceCreate(MaintenanceBase):
    pass

class MaintenanceUpdate(BaseModel):
    date: Optional[date] = None
    description: Optional[str] = None

class MaintenanceResponse(MaintenanceBase):
    id: int

    class Config:
        orm_mode = True