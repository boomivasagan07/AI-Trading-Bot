import requests
from app.config.config import settings


def get_access_token(code: str):
    url = "https://openapi.ctrader.com/apps/token"

    data = {
        "grant_type": "authorization_code",
        "code": code,
        "client_id": settings.CTRADER_CLIENT_ID,
        "client_secret": settings.CTRADER_CLIENT_SECRET,
        "redirect_uri": settings.CTRADER_REDIRECT_URI,
    }

    response = requests.post(url, data=data)

    return response.json()