from pydantic import BaseModel
from typing import Optional

class ChemicalBase(BaseModel):
    name: str
    formula: Optional[str] = None
    cas_number: Optional[str] = None

class ChemicalCreate(ChemicalBase):
    pass

class ChemicalUpdate(BaseModel):
    name: Optional[str] = None
    formula: Optional[str] = None
    cas_number: Optional[str] = None

class ChemicalResponse(ChemicalBase):
    id: int

    class Config:
        orm_mode = True