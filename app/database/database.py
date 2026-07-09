import sqlite3

DB_NAME = "trading.db"


class Database:

    def __init__(self):
        self.connection = sqlite3.connect(DB_NAME)
        self.cursor = self.connection.cursor()

    def create_tables(self):
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS trades(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            symbol TEXT,
            trade_type TEXT,
            entry REAL,
            stop_loss REAL,
            take_profit REAL,
            lot REAL,
            profit REAL,
            status TEXT,
            strategy TEXT,
            trade_time TEXT
        )
        """)
        self.connection.commit()

    def insert_trade(
        self,
        symbol,
        trade_type,
        entry,
        stop_loss,
        take_profit,
        lot,
        profit,
        status,
        strategy,
        trade_time
    ):
        self.cursor.execute("""
        INSERT INTO trades(
            symbol,
            trade_type,
            entry,
            stop_loss,
            take_profit,
            lot,
            profit,
            status,
            strategy,
            trade_time
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            symbol,
            trade_type,
            entry,
            stop_loss,
            take_profit,
            lot,
            profit,
            status,
            strategy,
            trade_time
        ))

        self.connection.commit()

    def get_all_trades(self):
        self.cursor.execute("SELECT * FROM trades")
        return self.cursor.fetchall()