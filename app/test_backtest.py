import yfinance as yf

from backtest.backtester import Backtester

df = yf.download(
    "GC=F",
    period="3mo",
    interval="1h",
    auto_adjust=True
)

if hasattr(df.columns, "nlevels") and df.columns.nlevels > 1:
    df.columns = df.columns.get_level_values(0)

tester = Backtester()

signals = tester.run(df)

print(f"Signals Generated : {len(signals)}")

print(signals[-5:])