
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(
    title="AD AI Backend",
    description="Personal AI Assistant API",
    version="1.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    message: str
    language: str = "auto"

class ChatResponse(BaseModel):
    reply: str
    assistant: str = "AD AI"

@app.get("/")
def home():
    return {
        "status": "online",
        "assistant": "AD AI",
        "message": "Welcome to AD AI Backend"
    }

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    message = request.message.strip()

    if not message:
        return ChatResponse(
            reply="Please enter a message."
        )

    return ChatResponse(
        reply="Hello! AD AI Backend received your message: " + message
    )
