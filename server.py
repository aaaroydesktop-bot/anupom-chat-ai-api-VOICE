from fastapi import FastAPI
from pydantic import BaseModel
import requests
import os

# ---------------- CONFIG ----------------
API_KEY = os.getenv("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")

app = FastAPI()

# -------- request body --------
class Message(BaseModel):
    message: str


# ---------------- AI FUNCTION ----------------
def ask_ai(user_message: str):

    # যদি key না থাকে
    if not API_KEY:
        return "Server AI key not configured."

    try:
        url = "https://openrouter.ai/api/v1/chat/completions"

        headers = {
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json",
            "HTTP-Referer": "https://anupom-ai.app",   # optional but recommended
            "X-Title": "Anupom Voice AI"
        }

        data = {
            "model": "openrouter/auto",   # auto model (সবচেয়ে safe)
            "messages": [
                {
                    "role": "system",
                    "content": "You are Jarvis, a helpful mobile voice assistant. Reply short and conversational."
                },
                {
                    "role": "user",
                    "content": user_message
                }
            ],
            "max_tokens": 200
        }

        response = requests.post(url, headers=headers, json=data, timeout=45)

        # OpenRouter error check
        if response.status_code != 200:
            print("OpenRouter error:", response.text)
            return "AI service is temporarily unavailable."

        result = response.json()

        # JSON structure check
        if "choices" not in result:
            print("Invalid response:", result)
            return "AI brain returned invalid response."

        reply = result["choices"][0]["message"]["content"]

        return reply.strip()

    except Exception as e:
        print("SERVER ERROR:", e)
        return "Server internal error."


# ---------------- API ROUTE ----------------
@app.get("/")
def home():
    return {"status": "Jarvis AI server running"}


@app.post("/chat")
def chat(msg: Message):
    user_text = msg.message
    reply = ask_ai(user_text)

    # সবসময় valid JSON return
    return {
        "reply": reply
    }
