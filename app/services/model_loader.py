import joblib
from functools import lru_cache
from app.config import MODEL_DIR

MODEL_FILES = {
    "Linear Regression": "linear_regression.joblib",
    "Random Forest": "random_forest.joblib",
    "HistGradientBoosting": "histgradientboosting.joblib"
}


@lru_cache(maxsize=None)
def load_model(model_name, clinic=None):

    if model_name == "SARIMA":
        clinic_name = clinic.lower().replace(" ", "_")
        filename = f"sarima_{clinic_name}.joblib"
    else:
        filename = MODEL_FILES[model_name]

    return joblib.load(MODEL_DIR / filename)


@lru_cache(maxsize=1)
def load_feature_config():
    return joblib.load(MODEL_DIR / "feature_config.joblib")