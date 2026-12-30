import joblib

from pathlib import Path
from functools import lru_cache

from model.preprocess import preprocess_input


MODEL_PATH = Path(__file__).resolve().parent / "churn_model.pkl"


@lru_cache(maxsize=1)
def load_model():

    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            "Trained model file was not found."
        )

    return joblib.load(MODEL_PATH)


def inference(data):

    model = load_model()

    processed_data = preprocess_input(data)

    prediction = model.predict(processed_data)[0]

    probability = model.predict_proba(
        processed_data
    )[0][1]

    result = {
        "prediction": int(prediction),

        "status": (
            "Churn" if prediction == 1
            else "No Churn"
        ),

        "churn_probability": float(probability),

        "retention_probability": float(
            1 - probability
        )
    }

    return result