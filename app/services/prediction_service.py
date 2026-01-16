import joblib
import pandas as pd
from app.ml.feature_builder import build_features

MODEL_PATH = "app/ml/models/new_used_model.pkl"
model = joblib.load(MODEL_PATH)


def predict_item_condition(item: dict):
    df = pd.DataFrame([item])
    features = build_features(df)

    proba = model.predict_proba(features)[0]
    pred = model.predict(features)[0]

    return {
        "predicted_condition": "used" if pred == 1 else "new",
        "confidence": float(max(proba))
    }