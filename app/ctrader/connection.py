from ctrader_open_api import Client, TcpProtocol, EndPoints, Protobuf
from twisted.internet import reactor

from ctrader_open_api.messages.OpenApiMessages_pb2 import (
    ProtoOAApplicationAuthReq,
    ProtoOAApplicationAuthRes,
    ProtoOAGetAccountListByAccessTokenReq,
    ProtoOAGetAccountListByAccessTokenRes,
    ProtoOAAccountAuthReq,
    ProtoOAAccountAuthRes,
    ProtoOASubscribeSpotsReq,
    ProtoOASpotEvent,
)

from app.ctrader.token_manager import load_tokens
from app.config.config import settings
from app.ctrader.account_login import create_account_auth
from app.ctrader.market_data import create_spot_subscription


client = Client(
    EndPoints.PROTOBUF_DEMO_HOST,
    EndPoints.PROTOBUF_PORT,
    TcpProtocol
)


def on_error(failure):
    print("❌ Error")
    print(failure)




ACCOUNT_ID = 47854177


ACCOUNT_ID = 47854177

def on_message(client, message):

    response = Protobuf.extract(message)

    # Application authenticated
    if message.payloadType == ProtoOAApplicationAuthRes().payloadType:
        print("✅ Application Authenticated")

        tokens = load_tokens()

        request = ProtoOAGetAccountListByAccessTokenReq()
        request.accessToken = tokens["accessToken"]

        client.send(request).addErrback(on_error)

    # Account list received
    elif message.payloadType == ProtoOAGetAccountListByAccessTokenRes().payloadType:
        print("✅ Account List Received")

        account = create_account_auth()
        client.send(account).addErrback(on_error)

    # Trading account authenticated
    elif message.payloadType == ProtoOAAccountAuthRes().payloadType:
        print("🎉 Trading Account Authenticated")

        spot_request = create_spot_subscription()
        client.send(spot_request).addErrback(on_error)

        print("📡 Subscribed to EURUSD")

    # Live spot price
    elif message.payloadType == ProtoOASpotEvent().payloadType:
        print("📈 LIVE EURUSD PRICE")
        print(response)

    # Any other message
    else:
        print("📩")
        print(response)
        
        
def connected(client):
    print("✅ Connected to cTrader Demo Server")

    request = ProtoOAApplicationAuthReq()
    request.clientId = settings.CTRADER_CLIENT_ID
    request.clientSecret = settings.CTRADER_CLIENT_SECRET

    client.send(request).addErrback(on_error)


def disconnected(client, reason):
    print("❌ Disconnected")
    print(reason)
    
    


client.setConnectedCallback(connected)
client.setDisconnectedCallback(disconnected)
client.setMessageReceivedCallback(on_message)

client.startService()

reactor.run()