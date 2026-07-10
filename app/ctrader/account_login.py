from ctrader_open_api.messages.OpenApiMessages_pb2 import ProtoOAAccountAuthReq
from app.ctrader.token_manager import load_tokens

ACCOUNT_ID = 47854177


def create_account_auth():
    tokens = load_tokens()

    req = ProtoOAAccountAuthReq()
    req.ctidTraderAccountId = ACCOUNT_ID
    req.accessToken = tokens["accessToken"]

    return req