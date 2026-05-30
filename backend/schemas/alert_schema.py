from pydantic import BaseModel
from typing import Optional


class AlertRequestSchema(BaseModel):
    report_id: Optional[str] = None
    contact_number: str
    message: str
