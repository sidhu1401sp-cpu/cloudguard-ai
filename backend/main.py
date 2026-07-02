from fastapi import FastAPI

app = FastAPI(
    title="CloudGuard AI",
    description="Cloud Security Posture Management Platform",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "status": "CloudGuard AI Running 🚀",
        "version": "1.0.0"
    }