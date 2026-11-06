
from pathlib import Path
import json

import joblib
import numpy as np
import pandas as pd

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field


# --------------------------------------------------
# 1. LOAD TRAINED MODEL AND FORM OPTIONS
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR / "models" / "house_price_model_final.pkl"
OPTIONS_PATH = BASE_DIR / "backend" / "form_options.json"

if not MODEL_PATH.exists():
    raise FileNotFoundError(f"Model not found: {MODEL_PATH}")

if not OPTIONS_PATH.exists():
    raise FileNotFoundError(f"Form options not found: {OPTIONS_PATH}")

model = joblib.load(MODEL_PATH)

with open(OPTIONS_PATH, "r", encoding="utf-8") as file:
    form_options = json.load(file)


# --------------------------------------------------
# 2. INITIALIZE FASTAPI
# --------------------------------------------------

app = FastAPI(
    title="Housing Price Prediction API",
    description="Predicts Indian property listing prices using an Extra Trees model.",
    version="1.0.0"
)


# --------------------------------------------------
# 3. CORS CONFIGURATION
# --------------------------------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# --------------------------------------------------
# 4. INPUT DATA SCHEMA
# --------------------------------------------------

class HouseInput(BaseModel):

    location: str = Field(min_length=1)

    carpet_area_sqft: float = Field(gt=0)

    bhk: float = Field(gt=0)

    bathroom: float | None = None

    balcony: float | None = None

    transaction: str | None = None

    furnishing: str | None = None

    facing: str | None = None

    ownership: str | None = None

    floor_number: float | None = None

    total_floors: float | None = None

    covered_parking: float | None = None

    open_parking: float | None = None


# --------------------------------------------------
# 5. HOME AND HEALTH ENDPOINTS
# --------------------------------------------------

@app.get("/")
def home():
    return {
        "message": "Housing Price Prediction API is running!",
        "model": "Extra Trees Regressor"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "model_loaded": model is not None
    }


# --------------------------------------------------
# 6. FORM OPTIONS ENDPOINT
# --------------------------------------------------

@app.get("/options")
def get_form_options():
    return form_options


# --------------------------------------------------
# 7. PRICE PREDICTION ENDPOINT
# --------------------------------------------------

@app.post("/predict")
def predict_price(data: HouseInput):

    try:

        input_data = pd.DataFrame([{
            "location": data.location,
            "Transaction": data.transaction,
            "Furnishing": data.furnishing,
            "facing": data.facing,
            "Bathroom": data.bathroom,
            "Balcony": data.balcony,
            "Ownership": data.ownership,
            "Carpet_Area_sqft": data.carpet_area_sqft,
            "BHK": data.bhk,
            "Floor_Number": data.floor_number,
            "Total_Floors": data.total_floors,
            "Covered_Parking": data.covered_parking,
            "Open_Parking": data.open_parking
        }])

        predicted_price = float(model.predict(input_data)[0])

        if not np.isfinite(predicted_price) or predicted_price <= 0:
            raise ValueError("Model returned an invalid prediction.")

        return {
            "success": True,
            "predicted_price": round(predicted_price, 2),
            "price_in_lakhs": round(predicted_price / 100000, 2),
            "model": "Extra Trees Regressor",
            "currency": "INR",
            "message": "Prediction generated successfully."
        }

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=f"Prediction failed: {str(error)}"
        )
