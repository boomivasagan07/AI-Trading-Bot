from datetime import datetime
import pytz


class SessionFilter:

    def __init__(self):
        self.utc = pytz.UTC

    def current_session(self):

        now = datetime.now(self.utc)

        hour = now.hour

        if 7 <= hour < 16:
            return "LONDON"

        elif 12 <= hour < 21:
            return "NEW_YORK"

        elif 0 <= hour < 7:
            return "ASIA"

        return "CLOSED"

    def can_trade(self):

        session = self.current_session()

        return session in ["LONDON", "NEW_YORK"]