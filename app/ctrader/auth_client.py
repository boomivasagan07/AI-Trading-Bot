from ctrader_open_api.messages.OpenApiMessages_pb2 import ProtoOAApplicationAuthReq
from app.config.config import settings


def create_app_auth_request():
    req = ProtoOAApplicationAuthReq()

    req.clientId = settings.CTRADER_CLIENT_ID
    req.clientSecret = settings.CTRADER_CLIENT_SECRET

    return req