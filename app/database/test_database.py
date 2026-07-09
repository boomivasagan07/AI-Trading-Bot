from database.database import Database
from datetime import datetime

db = Database()

db.create_tables()

db.insert_trade(
    "XAUUSD",
    "BUY",
    4050,
    4030,
    4090,
    0.01,
    40,
    "CLOSED",
    "EMA_RSI_ATR",
    str(datetime.now())
)

print(db.get_all_trades())