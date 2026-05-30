from fastapi import APIRouter

from schemas.alert_schema import AlertRequestSchema
from services.alert_service import send_alert

router = APIRouter(prefix="/api/alerts", tags=["Alerts"])


@router.post("/send")
async def send_emergency_alert(payload: AlertRequestSchema):
    return await send_alert(
        contact_number=payload.contact_number,
        message=payload.message,
        report_id=payload.report_id,
    )
