from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import pickle
import numpy as np
import re
import string
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import os

app = FastAPI()

# Allow CORS for local frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load model and vectorizer
with open("../lr_model.pkl", "rb") as f:
    
    model = pickle.load(f)
with open("../vectorizer.pkl", "rb") as f:
    vectorizer = pickle.load(f)

app.mount("/static", StaticFiles(directory="../frontend"), name="static")

def clean_text(text):
    text = text.lower()
    text = re.sub(r'\[.*?\]', '', text)
    text = re.sub(r'<.*?>+', '', text)
    text = re.sub(r'https?://\S+|www\.\S+', '', text)
    text = re.sub(r'[%s]' % re.escape(string.punctuation), '', text)
    text = re.sub(r'\n', '', text)
    text = re.sub(r'\w*\d\w*', '', text)
    text = re.sub(r'\s+', ' ', text).strip()
    text = re.sub(r'\b\w{1,2}\b', '', text)
    return text

class NewsRequest(BaseModel):
    text: str

@app.post("/predict")
def predict_news(req: NewsRequest):
    cleaned = clean_text(req.text)
    vec = vectorizer.transform([cleaned]).toarray()
    pred = model.predict(vec)[0]
    label = "Fake" if pred == 0 else "Real"
    return {"prediction": label}

@app.get("/")
def read_index():
    index_path = os.path.join(os.path.dirname(__file__), "../frontend/index.html")
    return FileResponse(index_path)
