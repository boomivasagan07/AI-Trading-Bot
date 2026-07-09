from services.executor import TradeExecutor

executor = TradeExecutor()

signal = {
    "signal": "BUY",
    "price": 4050,
    "atr": 20
}

trade = executor.execute_trade(signal)

print(trade)