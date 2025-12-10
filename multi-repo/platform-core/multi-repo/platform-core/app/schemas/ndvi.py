from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from uuid import UUID

class NDVIStats(BaseModel):
    """NDVI statistics for a field"""
    min_value: float
    max_value: float
    mean_value: float
    std_dev: float
    health_status: str
    prediction_confidence: float

class NDVIResult(BaseModel):
    """NDVI prediction result"""
    field_id: str
    ndvi: float
    health_status: str
    prediction_confidence: float
    generated_at: datetime
    model_version: str

    class Config:
        from_attributes = True

class NDVIQuery(BaseModel):
    """NDVI query parameters"""
    field_ids: List[str]
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None