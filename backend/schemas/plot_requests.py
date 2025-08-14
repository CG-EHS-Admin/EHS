from pydantic import BaseModel
from typing import Dict, Optional

class PlotRequestCreate(BaseModel):
    user_id: int
    plot_reason: str
    plot_engine: str
    axis_fields: Dict[str, str]
    data_source: Optional[str] = None
    config: Optional[str] = None