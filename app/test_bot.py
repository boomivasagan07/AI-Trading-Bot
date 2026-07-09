import yfinance as yf

from bot.trading_bot import TradingBot

df = yf.download(
    "GC=F",
    period="3mo",
    interval="1h",
    auto_adjust=True
)

if hasattr(df.columns, "nlevels") and df.columns.nlevels > 1:
    df.columns = df.columns.get_level_values(0)

bot = TradingBot()

result = bot.process(df)

print(result)