import logging
from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import pandas as pd
import numpy as np

# Logging config
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")

app = FastAPI()

scaler = joblib.load("model/scaler.joblib")
clf = joblib.load("model/supervised_model.joblib")

class Transaction(BaseModel):
    amount: float
    timestamp: str
    source_ip: str

@app.post("/predict")
def predict(tx: Transaction):
    logging.info(f"Received transaction: {tx}")
    ts = pd.to_datetime(tx.timestamp)
    features = np.array([[tx.amount, ts.hour, ts.minute] +
                         [int(x) for x in tx.source_ip.split('.')]])
    X_scaled = scaler.transform(features.reshape(1, -1))
    pred = clf.predict(X_scaled)[0]
    logging.info(f"Prediction: {{'anomaly': int(pred)}}")
    return {"anomaly": int(pred)}
