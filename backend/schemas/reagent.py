from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class ReagentBase(BaseModel):
    name: str
    catalog_number: Optional[str] = None
    supplier: Optional[str] = None
    lot_number: Optional[str] = None
    purity: Optional[float] = None
    concentration: Optional[float] = None
    concentration_unit: Optional[str] = None
    storage_location: Optional[str] = None
    storage_conditions: Optional[str] = None
    hazard_classification: Optional[str] = None
    sds_link: Optional[str] = None
    quantity: Optional[float] = None
    unit: Optional[str] = None
    preparation_date: Optional[datetime] = None
    expiration_date: Optional[datetime] = None
    notes: Optional[str] = None

class ReagentCreate(ReagentBase):
    pass

class ReagentUpdate(BaseModel):
    name: Optional[str] = None
    catalog_number: Optional[str] = None
    supplier: Optional[str] = None
    lot_number: Optional[str] = None
    purity: Optional[float] = None
    concentration: Optional[float] = None
    concentration_unit: Optional[str] = None
    storage_location: Optional[str] = None
    storage_conditions: Optional[str] = None
    hazard_classification: Optional[str] = None
    sds_link: Optional[str] = None
    quantity: Optional[float] = None
    unit: Optional[str] = None
    preparation_date: Optional[datetime] = None
    expiration_date: Optional[datetime] = None
    notes: Optional[str] = None

class ReagentResponse(ReagentBase):
    id: int
    user_id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        orm_mode = True