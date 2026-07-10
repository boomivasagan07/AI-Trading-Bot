from fastapi import APIRouter, Query
from fastapi.responses import RedirectResponse
from app.config.config import settings
from app.ctrader.oauth import get_access_token
from app.ctrader.token_manager import save_tokens

router = APIRouter(prefix="/auth", tags=["cTrader Auth"])

@router.get("/config")
def config():
    return {
        "client_id": settings.CTRADER_CLIENT_ID,
        "redirect_uri": settings.CTRADER_REDIRECT_URI,
        "secret_loaded": settings.CTRADER_CLIENT_SECRET is not None
    }

@router.get("/login")
def login():
    url = (
        "https://id.ctrader.com/my/settings/openapi/grantingaccess"
        f"?client_id={settings.CTRADER_CLIENT_ID}"
        f"&redirect_uri={settings.CTRADER_REDIRECT_URI}"
        f"&scope=trading"
    )

    return RedirectResponse(url)


@router.get("/callback")
def callback(code: str = Query(...)):
    token = get_access_token(code)
    save_tokens(token)
    return token