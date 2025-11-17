from flask import Flask, request, jsonify
from flask_cors import CORS
import requests

app = Flask(__name__)
CORS(app)

OPENAI_API_URL = "https://api.openai.com/v1/chat/completions"
OPENAI_KEY = "EMPTY"
MODEL = "gpt-4o-mini"

@app.post("/api/chat")
def chat():
    data = request.json
    user_msg = data.get("message", "")
    payload = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": "You are BrandConnect AI Assistant."},
            {"role": "user", "content": user_msg}
        ],
        "max_tokens": 200
    }
    headers = {"Authorization": f"Bearer {OPENAI_KEY}", "Content-Type": "application/json"}
    try:
        response = requests.post(OPENAI_API_URL, json=payload, headers=headers)
        reply = response.json()["choices"][0]["message"]["content"]
    except:
        reply = "Error: AI service not responding."
    return jsonify({"reply": reply})

@app.get("/")
def home():
    return "BrandConnect Backend Running Successfully!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
