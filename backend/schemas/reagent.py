from pydantic import BaseModel
from typing import Optional

class ReagentBase(BaseModel):
    name: str
    details: Optional[str] = None

class ReagentCreate(ReagentBase):
    pass

class ReagentUpdate(BaseModel):
    name: Optional[str] = None
    details: Optional[str] = None

class ReagentResponse(ReagentBase):
    id: int

    class Config:
        orm_mode = True