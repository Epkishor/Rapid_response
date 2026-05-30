from pathlib import Path
from dotenv import load_dotenv
import os

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

MONGODB_URL = os.getenv("MONGODB_URL", "mongodb://localhost:27017")
DATABASE_NAME = os.getenv("DATABASE_NAME", "accident_detection_db")
MODEL_PATH = BASE_DIR / os.getenv("MODEL_PATH", "ml_models/accident_cnn_model.h5")
UPLOAD_DIR = BASE_DIR / os.getenv("UPLOAD_DIR", "uploads")
FRONTEND_URL = os.getenv("FRONTEND_URL", "http://localhost:5173")

TWILIO_ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID", "")
TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN", "")
TWILIO_PHONE_NUMBER = os.getenv("TWILIO_PHONE_NUMBER", "")

UPLOAD_DIR.mkdir(exist_ok=True)
