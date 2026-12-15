from app.services.model_loader import load_model
from app.services.preprocessing import prepare_features
import pandas as pd
from fastapi import HTTPException


def predict_volume(request):

    model = load_model(request.model, request.clinic)

    if request.model == "SARIMA":

        last_date = pd.Timestamp(model.model.data.dates[-1])
        forecast_date = pd.Timestamp(request.appointment_date)

        steps = (forecast_date - last_date).days

        if steps <= 0:
            raise HTTPException(
                status_code=400,
                detail="Forecast date must be after the model training end date."
            )

        forecast = model.forecast(steps=steps)
        prediction = forecast.iloc[-1]

    else:

        features = prepare_features(request)
        prediction = model.predict(features)[0]

    return {
        "clinic": request.clinic,
        "appointment_date": request.appointment_date,
        "model": request.model,
        "predicted_volume": max(0, round(float(prediction)))
    }

from datetime import timedelta
from app.schemas import ForecastRequest


def predict_weekly_volume(request):

    forecasts = []

    for day in range(7):

        forecast_date = request.appointment_date + timedelta(days=day)

        daily_request = ForecastRequest(
            clinic=request.clinic,
            appointment_date=forecast_date,
            model=request.model,
            is_holiday=request.is_holiday,
            season=request.season
        )

        forecasts.append(predict_volume(daily_request))

    total_volume = sum(
        day["predicted_volume"] for day in forecasts
    )

    return {
        "clinic": request.clinic,
        "model": request.model,
        "start_date": request.appointment_date,
        "end_date": request.appointment_date + timedelta(days=6),
        "total_volume": total_volume,
        "average_daily_volume": round(total_volume / 7),
        "busiest_day": max(
            forecasts, key=lambda day: day["predicted_volume"]
        ),
        "quietest_day": min(
            forecasts, key=lambda day: day["predicted_volume"]
        ),
        "daily_forecasts": forecasts
    }