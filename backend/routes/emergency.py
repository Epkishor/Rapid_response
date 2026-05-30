from fastapi import APIRouter

from services.emergency_service import list_emergency_services, nearest_services

router = APIRouter(prefix="/api/emergency", tags=["Emergency Services"])


@router.get("/services")
def get_services():
    return list_emergency_services()


@router.get("/nearest")
def get_nearest_services(latitude: float, longitude: float, limit: int = 3):
    return nearest_services(latitude, longitude, limit)
