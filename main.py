from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import engine  # Keep this
import json
import os

app = FastAPI()

# FIX HERE: You must reference the 'engine' module first
bot = engine.InterviewEngine()
# --- LOAD YOUR DATASET ---
# This links your JSON config to your API
with open(os.path.join(os.path.dirname(__file__), "..", "config", "interview_config.json"), "r") as f:
    config = json.load(f)

class ChatRequest(BaseModel):
    history: list
    message: str
    role: str

@app.post("/ask")
async def ask_question(request: ChatRequest):
    try:
        # Get specific skills from your "Dataset" (JSON)
        role_info = config["roles"].get(request.role, "General Technical Topics")
        
        persona = f"You are a technical interviewer for a {request.role} role. Focus on: {role_info}"
        
        ai_msg = bot.get_response(request.history, request.message, persona)
        return {"response": ai_msg}
    except Exception as e:
        print(f"Backend Error: {e}")
        raise HTTPException(status_code=500, detail=str(e))