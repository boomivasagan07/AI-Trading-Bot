from ctrader_open_api.messages.OpenApiMessages_pb2 import (
    ProtoOAGetAccountListByAccessTokenReq,
)

from app.ctrader.token_manager import load_tokens


def create_account_list_request():
    tokens = load_tokens()

    req = ProtoOAGetAccountListByAccessTokenReq()
    req.accessToken = tokens["accessToken"]

    return req