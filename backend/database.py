from motor.motor_asyncio import AsyncIOMotorClient
from config import DATABASE_NAME, MONGODB_URL

client = AsyncIOMotorClient(MONGODB_URL)
database = client[DATABASE_NAME]

accident_reports_collection = database["accident_reports"]
alerts_collection = database["alerts"]


async def ping_database():
    await client.admin.command("ping")
