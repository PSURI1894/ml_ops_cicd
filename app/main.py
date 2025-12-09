from typing import List

import numpy as np
from fastapi import FastAPI
from pydantic import BaseModel

from .model import load_model, predict_one

app = FastAPI(
    title="MLOps CI/CD Demo",
    description="FastAPI app with CI/CD, retraining, and Docker build.",
    version="0.1.0",
)

model = load_model()


class IrisFeatures(BaseModel):
    features: List[float]


@app.get("/")
async def root():
    return {
        "message": "MLOps CI/CD demo running.",
        "usage": "POST feature list to /predict or explore /docs for an interactive UI.",
    }


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.post("/predict")
async def predict(payload: IrisFeatures):
    if len(payload.features) != 4:
        return {
            "error": "Expected exactly 4 numeric features corresponding to Iris data."
        }
    pred = predict_one(payload.features)
    return {"prediction": int(pred)}
