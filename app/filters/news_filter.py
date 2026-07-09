from datetime import datetime


class NewsFilter:

    def __init__(self):
        # Example high-impact news hours (UTC)
        self.news_hours = [12, 18]

    def can_trade(self):
        current_hour = datetime.utcnow().hour

        if current_hour in self.news_hours:
            return False

        return True