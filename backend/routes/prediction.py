from pathlib import Path
from uuid import uuid4

from fastapi import APIRouter, File, Form, UploadFile

from config import UPLOAD_DIR
from services.model_service import predict_accident
from services.report_service import create_report

router = APIRouter(prefix="/api", tags=["Prediction"])


@router.post("/predict")
async def predict(
    file: UploadFile = File(...),
    description: str = Form(default=""),
    contact_number: str = Form(default=""),
    latitude: float | None = Form(default=None),
    longitude: float | None = Form(default=None),
):
    image_bytes = await file.read()
    prediction = predict_accident(image_bytes)

    extension = Path(file.filename or "upload.jpg").suffix or ".jpg"
    filename = f"{uuid4().hex}{extension}"
    upload_path = UPLOAD_DIR / filename
    upload_path.write_bytes(image_bytes)

    report = await create_report(
        {
            "prediction": prediction["prediction"],
            "confidence": prediction["confidence"],
            "alert_required": prediction["alert_required"],
            "description": description,
            "contact_number": contact_number,
            "image_path": str(upload_path),
            "location": {
                "latitude": latitude,
                "longitude": longitude,
            },
        }
    )

    return {
        **prediction,
        "report_id": report["id"],
        "image_path": report["image_path"],
    }
