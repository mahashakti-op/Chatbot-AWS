from fastapi import FastAPI
from pydantic import BaseModel
from chatbot import chatbot_response

app = FastAPI()

class ChatRequest(BaseModel):
    user_id: int
    message: str

@app.post("/chat")
def chat(req: ChatRequest):
    reply = chatbot_response(req.message, req.user_id)
    return {"reply": reply}
