from flask import Flask, render_template, request, jsonify
import requests
import os
from datetime import datetime

app = Flask(__name__)

# Set your API key (better to load from environment variable)
OPENROUTER_API_KEY = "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"
OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/get", methods=["POST"])
def chatbot_response():
    user_message = request.json.get("message", "")

    # Call OpenRouter API
    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": "openai/gpt-3.5-turbo",   # you can change to other available models on OpenRouter
        "messages": [
            {"role": "system", "content": "You are a helpful chatbot built with Flask."},
            {"role": "user", "content": user_message}
        ]
    }

    try:
        response = requests.post(OPENROUTER_URL, headers=headers, json=data)
        response_json = response.json()
        bot_reply = response_json["choices"][0]["message"]["content"]
    except Exception as e:
        bot_reply = "Sorry, I could not reach the AI service."

    return jsonify({"response": bot_reply})

if __name__ == "__main__":
    app.run(debug=True)