import joblib 
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent   # fast_api/
MODEL_PATH = BASE_DIR / "models" / "rf_model.pkl"

model=None
try:
    model=joblib.load(MODEL_PATH)
    model_version='1.0.0'
    print("Model  loaded")
except Exception as e:
    raise FileNotFoundError(f"{MODEL_PATH}")


def prediction(input):
    if model==None:
            return "Modle did not loaded"
    data=pd.DataFrame([input])
    prob=model.predict_proba(data)[0][1]
    return round(prob,2)


