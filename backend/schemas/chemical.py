from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class ChemicalBase(BaseModel):
    name: str
    cas_number: Optional[str] = None
    molecular_formula: Optional[str] = None
    molecular_weight: Optional[float] = None
    purity: Optional[float] = None
    storage_location: Optional[str] = None
    hazard_classification: Optional[str] = None
    sds_link: Optional[str] = None
    quantity: Optional[float] = None
    unit: Optional[str] = None
    supplier: Optional[str] = None
    lot_number: Optional[str] = None
    purchase_date: Optional[datetime] = None
    expiration_date: Optional[datetime] = None
    notes: Optional[str] = None

class ChemicalCreate(ChemicalBase):
    pass

class ChemicalUpdate(BaseModel):
    name: Optional[str] = None
    cas_number: Optional[str] = None
    molecular_formula: Optional[str] = None
    molecular_weight: Optional[float] = None
    purity: Optional[float] = None
    storage_location: Optional[str] = None
    hazard_classification: Optional[str] = None
    sds_link: Optional[str] = None
    quantity: Optional[float] = None
    unit: Optional[str] = None
    supplier: Optional[str] = None
    lot_number: Optional[str] = None
    purchase_date: Optional[datetime] = None
    expiration_date: Optional[datetime] = None
    notes: Optional[str] = None

class ChemicalResponse(ChemicalBase):
    id: int
    user_id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        orm_mode = True