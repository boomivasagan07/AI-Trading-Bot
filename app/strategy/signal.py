from strategy.ema_strategy import calculate_ema
from strategy.rsi import calculate_rsi
from strategy.atr import calculate_atr


def generate_signal(df):
    # Calculate indicators
    df = calculate_ema(df)
    df = calculate_rsi(df)
    df = calculate_atr(df)

    # Get latest candle
    latest = df.iloc[-1]

    # Buy Signal
    if latest["EMA9"] > latest["EMA21"] and latest["RSI"] > 50:
        return {
            "signal": "BUY",
            "price": latest["Close"],
            "atr": latest["ATR"]
        }

    # Sell Signal
    elif latest["EMA9"] < latest["EMA21"] and latest["RSI"] < 50:
        return {
            "signal": "SELL",
            "price": latest["Close"],
            "atr": latest["ATR"]
        }

    # No Trade
    return {
        "signal": "HOLD",
        "price": latest["Close"],
        "atr": latest["ATR"]
    }