from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel

from app.model import predict_intent
from app.faq import get_faq_response


BASE_DIR = Path(__file__).resolve().parent.parent
STATIC_DIR = BASE_DIR / "static"


app = FastAPI(
    title="ShopNest AI Customer Support",
    description="AI-powered customer support chatbot",
    version="1.0.0"
)


# Serve frontend
app.mount(
    "/static",
    StaticFiles(directory=str(STATIC_DIR)),
    name="static"
)


class ChatRequest(BaseModel):
    message: str


class ChatResponse(BaseModel):
    message: str
    intent: str
    confidence: float
    response: str


@app.get("/")
def home():
    return FileResponse(STATIC_DIR / "index.html")


@app.post("/predict", response_model=ChatResponse)
def predict(request: ChatRequest):

    result = predict_intent(request.message)

    intent = result["intent"]
    confidence = result["confidence"]

    response = get_faq_response(intent)

    return {
        "message": request.message,
        "intent": intent,
        "confidence": confidence,
        "response": response
    }