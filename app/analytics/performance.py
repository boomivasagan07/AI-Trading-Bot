from database.database import Database


class PerformanceAnalytics:

    def __init__(self):
        self.db = Database()

    def summary(self):
        trades = self.db.get_all_trades()

        total = len(trades)

        wins = 0
        losses = 0
        profit = 0

        for trade in trades:

            pnl = trade[7]  # profit column

            profit += pnl

            if pnl > 0:
                wins += 1
            elif pnl < 0:
                losses += 1

        win_rate = 0

        if total > 0:
            win_rate = round((wins / total) * 100, 2)

        return {
            "Total Trades": total,
            "Wins": wins,
            "Losses": losses,
            "Win Rate": f"{win_rate}%",
            "Net Profit": profit
        }