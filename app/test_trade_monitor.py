from services.trade_monitor import TradeMonitor

monitor = TradeMonitor()

monitor.trade_opened(
    "XAUUSD",
    "BUY",
    4050,
    4040,
    4075
)

monitor.trade_closed(
    "XAUUSD",
    250
)