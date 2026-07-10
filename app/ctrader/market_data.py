from ctrader_open_api.messages.OpenApiMessages_pb2 import ProtoOASubscribeSpotsReq

ACCOUNT_ID = 47854177
EURUSD_SYMBOL_ID = 1


def create_spot_subscription():
    request = ProtoOASubscribeSpotsReq()

    request.ctidTraderAccountId = ACCOUNT_ID
    request.symbolId.append(EURUSD_SYMBOL_ID)
    request.subscribeToSpotTimestamp = True

    return request