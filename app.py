from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel
import joblib

# Load model and vectorizer
model = joblib.load("sentiment_model.pkl")
vectorizer = joblib.load("vectorizer.pkl")

app = FastAPI(
    title="Sentiment Analysis API",
    description="Predict Positive or Negative Sentiment",
    version="1.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class TextRequest(BaseModel):
    text: str

# Show frontend page at root URL
@app.get("/")
def home():
    return FileResponse("index.html")

# Prediction endpoint
@app.post("/predict")
def predict(data: TextRequest):

    vectorized_text = vectorizer.transform([data.text])

    prediction = model.predict(vectorized_text)[0]

    return {
        "sentiment": prediction
    }