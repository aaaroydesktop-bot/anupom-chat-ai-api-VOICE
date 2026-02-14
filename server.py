from fastapi import FastAPI
from pydantic import BaseModel
import requests

API_KEY = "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"

app = FastAPI()

class Message(BaseModel):
    message: str

def ask_ai(message):

    url = "https://openrouter.ai/api/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": "mistralai/mistral-7b-instruct",
        "messages": [
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": message}
        ]
    }

    response = requests.post(url, headers=headers, json=data)
    return response.json()["choices"][0]["message"]["content"]

@app.post("/chat")
def chat(msg: Message):
    reply = ask_ai(msg.message)
    return {"reply": reply}
