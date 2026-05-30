from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from config import FRONTEND_URL
from database import ping_database
from routes import alerts, emergency, prediction, reports

app = FastAPI(title="AI Accident Detection API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[FRONTEND_URL, "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(prediction.router)
app.include_router(reports.router)
app.include_router(emergency.router)
app.include_router(alerts.router)


@app.get("/")
def home():
    return {"message": "AI Accident Detection API is running"}


@app.get("/health")
async def health_check():
    await ping_database()
    return {"api": "ok", "database": "ok"}
