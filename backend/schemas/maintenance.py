from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class MaintenanceBase(BaseModel):
    equipment_id: int
    maintenance_type: Optional[str] = None
    description: Optional[str] = None
    performed_by: Optional[str] = None
    date_performed: datetime
    next_maintenance_date: Optional[datetime] = None
    status: Optional[str] = None
    parts_replaced: Optional[str] = None
    cost: Optional[float] = None
    documentation_link: Optional[str] = None
    notes: Optional[str] = None

class MaintenanceCreate(MaintenanceBase):
    pass

class MaintenanceUpdate(BaseModel):
    maintenance_type: Optional[str] = None
    description: Optional[str] = None
    performed_by: Optional[str] = None
    date_performed: Optional[datetime] = None
    next_maintenance_date: Optional[datetime] = None
    status: Optional[str] = None
    parts_replaced: Optional[str] = None
    cost: Optional[float] = None
    documentation_link: Optional[str] = None
    notes: Optional[str] = None

class MaintenanceResponse(MaintenanceBase):
    id: int
    user_id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        orm_mode = True