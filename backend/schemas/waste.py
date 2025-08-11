from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class WasteBase(BaseModel):
    description: str
    category: str
    hazard_classification: Optional[str] = None
    amount: float
    unit: str
    container_type: Optional[str] = None
    storage_location: Optional[str] = None
    generation_date: datetime
    disposal_date: Optional[datetime] = None
    disposal_method: Optional[str] = None
    disposed_by: Optional[str] = None
    notes: Optional[str] = None

class WasteCreate(WasteBase):
    pass

class WasteUpdate(BaseModel):
    description: Optional[str] = None
    category: Optional[str] = None
    hazard_classification: Optional[str] = None
    amount: Optional[float] = None
    unit: Optional[str] = None
    container_type: Optional[str] = None
    storage_location: Optional[str] = None
    generation_date: Optional[datetime] = None
    disposal_date: Optional[datetime] = None
    disposal_method: Optional[str] = None
    disposed_by: Optional[str] = None
    notes: Optional[str] = None

class WasteResponse(WasteBase):
    id: int
    user_id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        orm_mode = True