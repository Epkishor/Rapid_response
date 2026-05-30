from datetime import datetime, timezone

from config import TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN, TWILIO_PHONE_NUMBER
from database import alerts_collection


async def send_alert(contact_number: str, message: str, report_id: str | None = None):
    status = "simulated"
    provider_response = "Twilio credentials are not configured. Alert was simulated."

    if TWILIO_ACCOUNT_SID and TWILIO_AUTH_TOKEN and TWILIO_PHONE_NUMBER:
        from twilio.rest import Client

        client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)
        sms = client.messages.create(
            body=message,
            from_=TWILIO_PHONE_NUMBER,
            to=contact_number,
        )
        status = "sent"
        provider_response = sms.sid

    alert = {
        "report_id": report_id,
        "contact_number": contact_number,
        "message": message,
        "status": status,
        "provider_response": provider_response,
        "created_at": datetime.now(timezone.utc),
    }

    result = await alerts_collection.insert_one(alert)
    alert["id"] = str(result.inserted_id)
    return alert
