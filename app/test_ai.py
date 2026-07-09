from ai.decision_engine import DecisionEngine

engine = DecisionEngine()

signal = {
    "signal": "BUY",
    "price": 4050,
    "atr": 20
}

print(engine.evaluate(signal))