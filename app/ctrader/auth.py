from fastapi import APIRouter
from urllib.parse import quote
from app.config.config import settings

router = APIRouter(prefix="/auth", tags=["cTrader Auth"])


@router.get("/config")
def get_config():
    return {
        "client_id": settings.CTRADER_CLIENT_ID,
        "redirect_uri": settings.CTRADER_REDIRECT_URI,
        "status": "Ready"
    }


@router.get("/login")
def login():
    redirect = quote(settings.CTRADER_REDIRECT_URI, safe="")

    url = (
        "https://id.ctrader.com/my/settings/openapi/grantingaccess"
        f"?client_id={settings.CTRADER_CLIENT_ID}"
        f"&redirect_uri={redirect}"
        f"&scope=trading"
    )

    return {
        "login_url": url
    }