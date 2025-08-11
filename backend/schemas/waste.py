from pydantic import BaseModel
from typing import Optional

class WasteBase(BaseModel):
    name: str
    category: Optional[str] = None

class WasteCreate(WasteBase):
    pass

class WasteUpdate(BaseModel):
    name: Optional[str] = None
    category: Optional[str] = None

class WasteResponse(WasteBase):
    id: int

    class Config:
        orm_mode = True