import yfinance as yf

from strategy.signal import generate_signal

# Download historical data
df = yf.download(
    "GC=F",
    period="3mo",
    interval="1h",
    auto_adjust=True
)

# Fix MultiIndex columns
if hasattr(df.columns, "nlevels") and df.columns.nlevels > 1:
    df.columns = df.columns.get_level_values(0)

print(df.columns)
print(type(df["Close"]))
print(df.head())
print("Is Empty:", df.empty)
# Rename columns
df = df.rename(columns={
    "Open": "Open",
    "High": "High",
    "Low": "Low",
    "Close": "Close"
})

result = generate_signal(df)

print("\n===== SIGNAL =====")
print(result)