from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {
        "message": "AI-Driven DevOps Monitoring and Self-Recovery System Running Successfully"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }