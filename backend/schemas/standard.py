from pydantic import BaseModel
from typing import Optional

class StandardBase(BaseModel):
    name: str
    details: Optional[str] = None

class StandardCreate(StandardBase):
    pass

class StandardUpdate(BaseModel):
    name: Optional[str] = None
    details: Optional[str] = None

class StandardResponse(StandardBase):
    id: int

    class Config:
        orm_mode = True