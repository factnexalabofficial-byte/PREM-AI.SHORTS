from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(
    title="PREM AI CLIP MASTER",
    version="2.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

class AnalyzeRequest(BaseModel):
    transcript: str
    number_of_clips: int = 10
    clip_duration: int = 30

@app.get("/")
def home():
    return {
        "status": "online",
        "app": "PREM AI CLIP MASTER"
    }

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/analyze")
def analyze(data: AnalyzeRequest):
    transcript = data.transcript.strip()

    if not transcript:
        return {
            "status": "error",
            "message": "Transcript is required"
        }

    return {
        "status": "received",
        "message": "Transcript ready for AI analysis",
        "transcript_length": len(transcript),
        "requested_clips": min(max(data.number_of_clips, 1), 10),
        "clip_duration": data.clip_duration,
        "engine_status": "AI engine pending"
    }
