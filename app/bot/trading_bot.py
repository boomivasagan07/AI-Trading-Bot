from strategy.signal import generate_signal
from ai.decision_engine import DecisionEngine
from filters.session_filter import SessionFilter
from filters.news_filter import NewsFilter
from risk.daily_limit import DailyRiskManager
from risk.position_size import PositionSizer
from services.executor import TradeExecutor


class TradingBot:

    def __init__(self):
        self.ai = DecisionEngine()
        self.session = SessionFilter()
        self.news = NewsFilter()
        self.risk = DailyRiskManager(100)
        self.position = PositionSizer()
        self.executor = TradeExecutor()

    def process(self, dataframe, balance=1000):

        signal = generate_signal(dataframe)

        if signal["signal"] == "HOLD":
            return "No Signal"

        if not self.session.can_trade():
            return "Blocked by Session Filter"

        if not self.news.can_trade():
            return "Blocked by News Filter"

        if not self.risk.can_trade():
            return "Daily Loss Limit Reached"

        decision = self.ai.evaluate(signal)

        if not decision["approved"]:
            return decision["reason"]

        lot = self.position.calculate(
            balance=balance,
            risk_percent=1,
            stop_loss_pips=max(signal["atr"], 1)
        )

        signal["lot"] = lot

        trade = self.executor.execute_trade(signal)

        return trade