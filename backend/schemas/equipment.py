from pydantic import BaseModel
from typing import Optional

class EquipmentBase(BaseModel):
    name: str
    serial_number: Optional[str] = None

class EquipmentCreate(EquipmentBase):
    pass

class EquipmentUpdate(BaseModel):
    name: Optional[str] = None
    serial_number: Optional[str] = None

class EquipmentResponse(EquipmentBase):
    id: int

    class Config:
        orm_mode = True