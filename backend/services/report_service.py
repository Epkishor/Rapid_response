from datetime import datetime, timezone
from bson import ObjectId

from database import accident_reports_collection


def serialize_report(report):
    report["id"] = str(report["_id"])
    del report["_id"]
    return report


async def create_report(report_data):
    report = {
        **report_data,
        "created_at": datetime.now(timezone.utc),
    }
    result = await accident_reports_collection.insert_one(report)
    saved_report = await accident_reports_collection.find_one({"_id": result.inserted_id})
    return serialize_report(saved_report)


async def get_reports(limit: int = 20):
    cursor = accident_reports_collection.find().sort("created_at", -1).limit(limit)
    reports = await cursor.to_list(length=limit)
    return [serialize_report(report) for report in reports]


async def get_report(report_id: str):
    report = await accident_reports_collection.find_one({"_id": ObjectId(report_id)})
    if not report:
        return None
    return serialize_report(report)
