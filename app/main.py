from fastapi import FastAPI
from app.routers import forecast

from app.config import (
    APP_NAME,
    APP_VERSION,
    CLINICS,
    TARGET_DEFINITION
)

app = FastAPI(
    title=APP_NAME,
    version=APP_VERSION,
    description="Appointment volume forecasting for Nexora Care Flow clinics."
)

app.include_router(forecast.router)

@app.get("/", tags=["General"])
def home():
    return {
        "application": APP_NAME,
        "version": APP_VERSION,
        "status": "running"
    }


@app.get("/health", tags=["General"])
def health():
    return {"status": "healthy"}


@app.get("/clinics", tags=["Clinics"])
def get_clinics():
    return {
        "total": len(CLINICS),
        "clinics": CLINICS,
        "forecast_target": TARGET_DEFINITION
    }