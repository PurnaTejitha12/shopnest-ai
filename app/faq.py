import json
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent

FAQ_PATH = BASE_DIR / "data" / "faq.json"


with open(FAQ_PATH, "r", encoding="utf-8") as file:
    FAQ_DATA = json.load(file)


def get_faq_response(intent):

    if intent in FAQ_DATA:
        return FAQ_DATA[intent]["response"]

    return (
        "I'm sorry, I couldn't find a relevant answer. "
        "Please contact our customer support team."
    )