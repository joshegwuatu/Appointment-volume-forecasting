from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent

MODEL_DIR = PROJECT_DIR / "models"

APP_NAME = "Nexora Care Flow Forecasting API"
APP_VERSION = "1.0.0"

CLINICS = [
    "Downtown Express",
    "Hillcrest",
    "Lakeside",
    "Riverside"
]

TARGET = "AppointmentVolume"
TARGET_DEFINITION = "Completed + No-Show"