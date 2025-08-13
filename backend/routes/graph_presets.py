from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from backend.database import get_db
from backend.models.graph_presets import GraphPreset
from pydantic import BaseModel

router = APIRouter()

class GraphPresetCreate(BaseModel):
    name: str
    description: str = None
    graph_type: str
    x_axis_field: str
    y_axis_field: str
    data_source: str
    config: str = None
    created_by: int
    is_public: bool = False

@router.get("/graph-presets", response_model=List[dict])
def list_graph_presets(db: Session = Depends(get_db)):
    return [g.to_dict() for g in db.query(GraphPreset).all()]

@router.get("/graph-presets/{preset_id}", response_model=dict)
def get_graph_preset(preset_id: int, db: Session = Depends(get_db)):
    g = db.query(GraphPreset).get(preset_id)
    if not g:
        raise HTTPException(status_code=404, detail="Graph preset not found")
    return g.to_dict()

@router.post("/graph-presets", response_model=dict, status_code=status.HTTP_201_CREATED)
def create_graph_preset(preset: GraphPresetCreate, db: Session = Depends(get_db)):
    g = GraphPreset(**preset.dict())
    db.add(g)
    db.commit()
    db.refresh(g)
    return g.to_dict()

@router.put("/graph-presets/{preset_id}", response_model=dict)
def update_graph_preset(preset_id: int, preset: GraphPresetCreate, db: Session = Depends(get_db)):
    g = db.query(GraphPreset).get(preset_id)
    if not g:
        raise HTTPException(status_code=404, detail="Graph preset not found")
    for k, v in preset.dict().items():
        setattr(g, k, v)
    db.commit()
    return g.to_dict()

@router.delete("/graph-presets/{preset_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_graph_preset(preset_id: int, db: Session = Depends(get_db)):
    g = db.query(GraphPreset).get(preset_id)
    if not g:
        raise HTTPException(status_code=404, detail="Graph preset not found")
    db.delete(g)
    db.commit()