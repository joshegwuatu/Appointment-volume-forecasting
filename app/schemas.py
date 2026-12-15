from datetime import date
from typing import List
from typing_extensions import Literal
from pydantic import BaseModel


class ForecastRequest(BaseModel):
    clinic: Literal[
        "Downtown Express",
        "Hillcrest",
        "Lakeside",
        "Riverside"
    ]

    appointment_date: date

    model: Literal[
        "Linear Regression",
        "Random Forest",
        "HistGradientBoosting"
    ] = "Random Forest"

    is_holiday: bool

    season: Literal[
        "Standard",
        "Flu Season",
        "Allergy Season"
    ]

    model: Literal[
    "Linear Regression",
    "Random Forest",
    "HistGradientBoosting",
    "SARIMA"
] = "Random Forest"


class ForecastResponse(BaseModel):
    clinic: str
    appointment_date: date
    model: str
    predicted_volume: int


class WeeklyForecastRequest(ForecastRequest):
    pass


class WeeklyForecastResponse(BaseModel):
    clinic: str
    model: str
    start_date: date
    end_date: date
    total_volume: int
    average_daily_volume: int
    busiest_day: ForecastResponse
    quietest_day: ForecastResponse
    daily_forecasts: List[ForecastResponse]

    