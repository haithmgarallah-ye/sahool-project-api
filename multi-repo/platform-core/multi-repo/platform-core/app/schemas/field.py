# SAHOOL Field Schemas v6.8.4

from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from uuid import UUID


class FieldBase(BaseModel):
    name: str
    boundary_geojson: dict
    area_hectares: Optional[float] = None
    crop_type: Optional[str] = None


class FieldCreate(FieldBase):
    pass


class FieldUpdate(FieldBase):
    pass


class FieldResponse(FieldBase):
    id: UUID
    tenant_id: UUID
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True   # ✅ FIX: cleaned from invalid unicode
