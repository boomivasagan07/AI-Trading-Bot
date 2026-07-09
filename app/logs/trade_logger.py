import csv
import os
from datetime import datetime

LOG_FILE = "trade_history.csv"

class TradeLogger:

    def __init__(self):
        if not os.path.exists(LOG_FILE):
            with open(LOG_FILE, "w", newline="") as file:
                writer = csv.writer(file)
                writer.writerow([
                    "Date",
                    "Type",
                    "Entry",
                    "StopLoss",
                    "TakeProfit",
                    "Lot"
                ])

    def log_trade(self, trade):

        with open(LOG_FILE, "a", newline="") as file:

            writer = csv.writer(file)

            writer.writerow([
                datetime.now(),
                trade["type"],
                trade["price"],
                trade["sl"],
                trade["tp"],
                trade["lot"]
            ])

        print("Trade Saved Successfully")