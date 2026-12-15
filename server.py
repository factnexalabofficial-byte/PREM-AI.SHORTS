
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="PREM AI CLIP MASTER",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {
        "status": "online",
        "app": "PREM AI CLIP MASTER",
        "message": "Backend is running"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy",
        "engine": "PREM AI CLIP MASTER"
    }

@app.post("/analyze")
def analyze(data: dict):
    transcript = data.get("transcript", "")

    if not transcript:
        return {
            "status": "error",
            "message": "Transcript is required"
        }

    return {
        "status": "received",
        "message": "Transcript received successfully",
        "transcript_length": len(transcript)
    }
