from database.database import Database
from datetime import datetime

db = Database()

db.create_tables()

db.insert_trade(
    "XAUUSD",              # symbol
    "BUY",                 # trade_type
    4050,                  # entry
    4030,                  # stop_loss
    4090,                  # take_profit
    0.01,                  # lot
    40,                    # profit
    "CLOSED",              # status
    "EMA_RSI_ATR",         # strategy
    str(datetime.now())    # trade_time
)

print(db.get_all_trades())