from notifications.telegram import TelegramNotifier


class TradeMonitor:

    def __init__(self):
        self.telegram = TelegramNotifier()

    def trade_opened(self, symbol, side, entry, sl, tp):

        message = f"""
📈 Trade Opened

Symbol : {symbol}
Side : {side}
Entry : {entry}
SL : {sl}
TP : {tp}
"""

        self.telegram.send_message(message)

    def trade_closed(self, symbol, profit):

        message = f"""
✅ Trade Closed

Symbol : {symbol}

Profit : {profit}
"""

        self.telegram.send_message(message)