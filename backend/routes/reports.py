from fastapi import APIRouter, HTTPException

from services.report_service import get_report, get_reports

router = APIRouter(prefix="/api/reports", tags=["Reports"])


@router.get("")
async def list_reports(limit: int = 20):
    return await get_reports(limit)


@router.get("/{report_id}")
async def retrieve_report(report_id: str):
    report = await get_report(report_id)
    if not report:
        raise HTTPException(status_code=404, detail="Report not found")
    return report
