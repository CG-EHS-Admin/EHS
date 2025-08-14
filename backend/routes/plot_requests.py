from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from backend.database import get_db
from backend.models.analytics import PlotRequest
from backend.schemas.plot_requests import PlotRequestCreate
import json

router = APIRouter(prefix="/plot-requests", tags=["Plot Requests"])

@router.post("/")
def create_plot_request(request: PlotRequestCreate, db: Session = Depends(get_db)):
    axis_fields_json = json.dumps(request.axis_fields)
    new_request = PlotRequest(
        user_id=request.user_id,
        plot_reason=request.plot_reason,
        plot_engine=request.plot_engine,
        axis_fields=axis_fields_json,
        data_source=request.data_source,
        config=request.config
    )
    db.add(new_request)
    db.commit()
    db.refresh(new_request)
    return new_request.to_dict()