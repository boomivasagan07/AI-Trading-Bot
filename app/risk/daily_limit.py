class DailyRiskManager:

    def __init__(self, max_daily_loss):

        self.max_daily_loss = max_daily_loss
        self.current_loss = 0

    def add_trade(self, profit):

        if profit < 0:
            self.current_loss += abs(profit)

    def can_trade(self):

        return self.current_loss < self.max_daily_loss

    def status(self):

        return {
            "Current Loss": self.current_loss,
            "Max Daily Loss": self.max_daily_loss,
            "Trading Allowed": self.can_trade()
        }