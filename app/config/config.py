from dotenv import load_dotenv
import os

load_dotenv()

class Settings:

    # cTrader
    CTRADER_CLIENT_ID = os.getenv("CTRADER_CLIENT_ID")
    CTRADER_CLIENT_SECRET = os.getenv("CTRADER_CLIENT_SECRET")
    CTRADER_REDIRECT_URI = os.getenv("CTRADER_REDIRECT_URI")

    # Trading
    SYMBOL = os.getenv("SYMBOL")
    TIMEFRAME = os.getenv("TIMEFRAME")
    LOT_SIZE = float(os.getenv("LOT_SIZE"))

    # Database
    DATABASE_URL = os.getenv("DATABASE_URL")

    # Security
    SECRET_KEY = os.getenv("SECRET_KEY")
    ALGORITHM = os.getenv("ALGORITHM")

    # Telegram
    TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
    TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

settings = Settings()