class DecisionEngine:

    def evaluate(self, signal):

        if signal["signal"] == "HOLD":
            return {
                "approved": False,
                "reason": "No trading signal"
            }

        if signal["atr"] < 15:
            return {
                "approved": False,
                "reason": "Low volatility"
            }

        return {
            "approved": True,
            "reason": "Signal Approved"
        }