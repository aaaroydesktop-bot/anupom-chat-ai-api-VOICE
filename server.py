from fastapi import FastAPI
from pydantic import BaseModel
import requests
import os

app = FastAPI()

API_KEY = os.getenv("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")

class Message(BaseModel):
    message: str


def ask_ai(user_message: str):

    if not API_KEY:
        return "AI key not set on server."

    try:
        url = "https://openrouter.ai/api/v1/chat/completions"

        headers = {
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json"
        }

        data = {
            "model": "openrouter/auto",
            "messages": [
                {"role": "system", "content": "You are Jarvis, a friendly mobile voice assistant. Keep answers short."},
                {"role": "user", "content": user_message}
            ],
            "max_tokens": 150
        }

        response = requests.post(url, headers=headers, json=data, timeout=60)

        # যদি OpenRouter error দেয়
        try:
            result = response.json()
        except:
            print("Non JSON response:", response.text)
            return "AI server returned invalid data."

        # যদি choices না থাকে
        if "choices" not in result:
            print("OpenRouter error:", result)
            return "AI brain not responding."

        reply = result["choices"][0]["message"]["content"]
        return reply.strip()

    except Exception as e:
        print("SERVER CRASH:", e)
        return "Server internal error."


@app.get("/")
def home():
    return {"status": "Jarvis AI server running"}


@app.post("/chat")
def chat(msg: Message):
    reply = ask_ai(msg.message)
    return {"reply": reply}
