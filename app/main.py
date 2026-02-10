from fastapi.responses import FileResponse, JSONResponse
from fastapi import FastAPI, Form
from fastapi.responses import FileResponse
import pickle
import pandas as pd

app = FastAPI()

with open("model/crop_yield_model.pkl", "rb") as f:
    model = pickle.load(f)

with open("model/encoder.pkl", "rb") as f:
    encoder = pickle.load(f)

@app.get("/")
def home():
    return FileResponse("ui/ui.html")


@app.get("/options")
def get_options():
    crops = list(encoder.categories_[0])
    seasons = list(encoder.categories_[1])
    states = list(encoder.categories_[2])

    return JSONResponse({
        "crops": crops,
        "seasons": seasons,
        "states": states
    })


@app.post("/predict")
def predict(
    crop: str = Form(...),
    state: str = Form(...),
    season: str = Form(...),
    rainfall: float = Form(...),
    area: float = Form(...)
):
    import numpy as np

    # encode categorical using SAME encoder
    cat = encoder.transform([[crop, season, state]])

    # numeric features
    num = np.array([[area, rainfall, 0]])

    # combine exactly like training
    X = np.hstack([num, cat])

    import numpy as np
    prediction = np.expm1(model.predict(X)[0])

    return {"predicted_yield": round(float(prediction), 2)}
