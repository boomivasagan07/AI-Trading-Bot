from app.ctrader.auth import router as auth_router
from fastapi import FastAPI
from app.api.account import router as account_router

app = FastAPI(
    title="AI Trading Platform",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "project": "AI Trading Platform",
        "status": "Running"
    }

@app.get("/health")
def health():
    return {
        "status": "Healthy"
    }

app.include_router(account_router)
app.include_router(auth_router)