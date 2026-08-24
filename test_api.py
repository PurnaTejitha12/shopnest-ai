import requests

URL = "http://127.0.0.1:8000/predict"

test_messages = [
    "Where is my order?",
    "When will my package arrive?",
    "Track my order please",
    "Order tracking update needed",
    "Has my order shipped yet?",
    "I want to return this product",
    "How do I initiate a return?",
    "Return policy for electronics"
]

for message in test_messages:

    response = requests.post(
        URL,
        json={"message": message}
    )

    print("=" * 70)
    print("Message:", message)
    print("Response:", response.json())