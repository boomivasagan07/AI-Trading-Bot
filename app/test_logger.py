from logs.trade_logger import TradeLogger

logger = TradeLogger()

trade = {
    "type": "BUY",
    "price": 4050,
    "sl": 4030,
    "tp": 4090,
    "lot": 0.01
}

logger.log_trade(trade)