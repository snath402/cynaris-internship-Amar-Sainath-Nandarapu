
from fastapi import FastAPI

app = FastAPI(
    title="AI/ML Internship Project",
    description="My first ML engineering application",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "AI/ML Internship application is running!",
        "status": "success"
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }
