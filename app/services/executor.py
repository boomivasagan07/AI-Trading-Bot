from database.database import Database
from datetime import datetime


class TradeExecutor:

    def __init__(self):
        self.db = Database()

    def execute_trade(self, signal):

        trade = {
            "symbol": "XAUUSD",
            "trade_type": signal["signal"],
            "entry": signal["price"],
            "stop_loss": signal["price"] - signal["atr"] if signal["signal"] == "BUY" else signal["price"] + signal["atr"],
            "take_profit": signal["price"] + (signal["atr"] * 2) if signal["signal"] == "BUY" else signal["price"] - (signal["atr"] * 2),
            "lot": signal["lot"],
            "profit": 0,
            "status": "OPEN",
            "strategy": "EMA_RSI_ATR",
            "trade_time": str(datetime.now())
        }

        self.db.insert_trade(
            trade["symbol"],
            trade["trade_type"],
            trade["entry"],
            trade["stop_loss"],
            trade["take_profit"],
            trade["lot"],
            trade["profit"],
            trade["status"],
            trade["strategy"],
            trade["trade_time"]
        )

        return trade