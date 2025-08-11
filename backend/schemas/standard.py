from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class StandardBase(BaseModel):
    name: str
    catalog_number: Optional[str] = None
    type: Optional[str] = None
    concentration: Optional[float] = None
    concentration_unit: Optional[str] = None
    matrix: Optional[str] = None
    supplier: Optional[str] = None
    lot_number: Optional[str] = None
    certificate_link: Optional[str] = None
    storage_location: Optional[str] = None
    storage_conditions: Optional[str] = None
    preparation_date: Optional[datetime] = None
    expiration_date: Optional[datetime] = None
    notes: Optional[str] = None

class StandardCreate(StandardBase):
    pass

class StandardUpdate(BaseModel):
    name: Optional[str] = None
    catalog_number: Optional[str] = None
    type: Optional[str] = None
    concentration: Optional[float] = None
    concentration_unit: Optional[str] = None
    matrix: Optional[str] = None
    supplier: Optional[str] = None
    lot_number: Optional[str] = None
    certificate_link: Optional[str] = None
    storage_location: Optional[str] = None
    storage_conditions: Optional[str] = None
    preparation_date: Optional[datetime] = None
    expiration_date: Optional[datetime] = None
    notes: Optional[str] = None

class StandardResponse(StandardBase):
    id: int
    user_id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        orm_mode = True