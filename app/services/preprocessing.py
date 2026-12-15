import pandas as pd

from app.services.model_loader import load_feature_config


def prepare_features(request):

    date = pd.Timestamp(request.appointment_date)

    data = pd.DataFrame([{
        "ClinicName": request.clinic,
        "DayOfWeek": date.dayofweek,
        "Month": date.month,
        "Year": date.year,
        "WeekOfYear": int(date.isocalendar()[1]),
        "IsHoliday": int(request.is_holiday),
        "SeasonFlag": request.season
    }])

    config = load_feature_config()

    data = data[config["features"]]

    encoded = pd.get_dummies(
        data,
        columns=["ClinicName", "SeasonFlag", "DayOfWeek"],
        dtype=int
    ).astype(float)

    return encoded.reindex(
        columns=config["encoded_columns"],
        fill_value=0.0
    )