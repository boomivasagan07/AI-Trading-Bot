from fastapi import APIRouter

router = APIRouter()

@router.get("/account")
def get_account():
    return {
        "broker": "IC Markets",
        "platform": "cTrader",
        "status": "Connected",
        "balance": 10000,
        "equity": 10000,
        "currency": "USD"
    }