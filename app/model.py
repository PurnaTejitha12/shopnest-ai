import joblib
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR / "models" / "shopnest_intent_model.joblib"

model = joblib.load(MODEL_PATH)


def predict_intent(text):

    probabilities = model.predict_proba([text])[0]

    index = probabilities.argmax()

    intent = model.classes_[index]

    confidence = probabilities[index]

    return {
        "intent": intent,
        "confidence": round(float(confidence), 4)
    }