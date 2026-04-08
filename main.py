from fastapi import FastAPI, Request
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from agents.orchestrator import orchestrator
from twilio.twiml.messaging_response import MessagingResponse

app = FastAPI(
    title="KisanDin API",
    description="India's first proactive AI farming assistant — multi-agent system",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    user_id: str
    message: str

@app.get("/")
def home():
    return {
        "message": "KisanDin running 🚀",
        "agents": ["orchestrator", "crop_agent", "task_agent", "notes_agent", "calendar_agent", "memory_agent"],
        "tools": ["task_tool", "notes_tool", "calendar_tool", "weather_agent"],
        "docs": "/docs"
    }

@app.post("/chat")
def chat(req: ChatRequest):
    try:
        ai_reply = orchestrator(req.user_id, req.message)
        return {
            "user_id": req.user_id,
            "message": req.message,
            "ai_reply": ai_reply
        }
    except Exception as e:
        return {"error": "Something went wrong", "details": str(e)}

@app.post("/whatsapp")
async def whatsapp_reply(request: Request):
    try:
        form = await request.form()
        incoming_msg = form.get("Body", "")
        user_id = form.get("From", "unknown")
        ai_reply = orchestrator(user_id, incoming_msg)
        resp = MessagingResponse()
        resp.message(ai_reply)
        return str(resp)
    except Exception as e:
        resp = MessagingResponse()
        resp.message("Kuch error aa gaya 😔, thodi der baad try karo.")
        return str(resp)
