from datetime import datetime
from pydantic import BaseModel, Field
from typing import Optional


class LocationSchema(BaseModel):
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    address: Optional[str] = None


class ReportCreateSchema(BaseModel):
    prediction: str
    confidence: float
    alert_required: bool
    description: Optional[str] = None
    contact_number: Optional[str] = None
    image_path: Optional[str] = None
    location: LocationSchema = Field(default_factory=LocationSchema)


class ReportResponseSchema(ReportCreateSchema):
    id: str
    created_at: datetime
