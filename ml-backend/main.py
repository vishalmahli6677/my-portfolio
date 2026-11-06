
import joblib
import numpy as np

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sentence_transformers import SentenceTransformer


# Initialize FastAPI
app = FastAPI(
    title="Sentiment Analysis API",
    description="BERT Embeddings + SVM Sentiment Classifier",
    version="1.0"
)


# Allow requests from Next.js
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Load trained models once when the API starts
print("Loading sentiment model...")

svm_model = joblib.load(
    "saved_models/svm.joblib"
)

embedding_model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

print("Models loaded successfully!")


# Request structure
class ReviewRequest(BaseModel):
    review: str


# Health check endpoint
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "message": "Sentiment Analysis API is running"
    }


# Sentiment prediction endpoint
@app.post("/predict")
def predict_sentiment(data: ReviewRequest):

    if not data.review.strip():
        return {
            "error": "Review cannot be empty"
        }

    # Generate BERT embeddings
    embedding = embedding_model.encode(
        [data.review],
        convert_to_numpy=True
    )

    # Predict sentiment
    prediction = int(svm_model.predict(embedding)[0])

    sentiment = "Positive" if prediction == 1 else "Negative"

    return {
        "review": data.review,
        "sentiment": sentiment,
        "model": "SVM + all-MiniLM-L6-v2"
    }
