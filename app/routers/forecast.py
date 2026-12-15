from fastapi import APIRouter

from app.schemas import ForecastRequest, ForecastResponse
from app.services.forecast_service import predict_volume


router = APIRouter(
    prefix="/forecast",
    tags=["Forecasting"]
)


@router.post("/daily", response_model=ForecastResponse)
def daily_forecast(request: ForecastRequest):

    return predict_volume(request)

from app.schemas import (
    WeeklyForecastRequest,
    WeeklyForecastResponse
)

from app.services.forecast_service import predict_weekly_volume


@router.post("/weekly", response_model=WeeklyForecastResponse)
def weekly_forecast(request: WeeklyForecastRequest):

    return predict_weekly_volume(request)