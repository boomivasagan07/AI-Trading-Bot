class TradeExecutor:
    def __init__(self):
        self.open_trade = None

    def open_buy(self, price, sl, tp, lot):
        self.open_trade = {
            "type": "BUY",
            "price": price,
            "sl": sl,
            "tp": tp,
            "lot": lot
        }
        print("BUY ORDER")
        print(self.open_trade)

    def open_sell(self, price, sl, tp, lot):
        self.open_trade = {
            "type": "SELL",
            "price": price,
            "sl": sl,
            "tp": tp,
            "lot": lot
        }
        print("SELL ORDER")
        print(self.open_trade)

    def close_trade(self):
        print("Trade Closed")
        self.open_trade = None