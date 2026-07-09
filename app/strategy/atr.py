from ta.volatility import AverageTrueRange

def calculate_atr(df):
    atr = AverageTrueRange(
        high=df["High"],
        low=df["Low"],
        close=df["Close"],
        window=14
    )
    df["ATR"] = atr.average_true_range()
    return df