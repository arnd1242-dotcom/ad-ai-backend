
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import re

app = FastAPI(title="AD AI Backend", version="1.1")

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
    detected_language: str = "unknown"

def detect_language(message):
    if re.search(r"[\u0900-\u097F]", message):
        return "Hindi"

    hindi_words = {
        "hai", "hain", "kaise", "kya", "kyun",
        "nahi", "mera", "meri", "tum", "aap",
        "mujhe", "chahiye", "karo", "batao",
        "mein", "aur", "theek", "ho"
    }

    words = set(re.findall(r"[a-zA-Z]+", message.lower()))

    if words.intersection(hindi_words):
        return "Hinglish"

    return "English"

@app.get("/")
def home():
    return {
        "status": "online",
        "assistant": "AD AI"
    }

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    message = request.message.strip()

    if not message:
        return ChatResponse(reply="Please enter a message.")

    language = request.language

    if language == "auto":
        language = detect_language(message)

    if language == "Hindi":
        reply = "आपका संदेश मिल गया है। हिंदी भाषा परीक्षण सफल रहा।"
    elif language == "Hinglish":
        reply = "Aapka message mil gaya! Hinglish test successful raha."
    else:
        reply = "Your message was received. English test successful."

    return ChatResponse(
        reply=reply,
        detected_language=language
    )
    
