from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Moto Agent MVP")


class ChatRequest(BaseModel):
    phone: str
    message: str


@app.get("/")
def home():
    return {
        "status": "ok",
        "message": "Moto Agent backend is running"
    }


@app.post("/dev/chat")
def dev_chat(request: ChatRequest):
    return {
        "phone": request.phone,
        "message_received": request.message,
        "reply": "Mensaje recibido por el agente del taller."
    }
