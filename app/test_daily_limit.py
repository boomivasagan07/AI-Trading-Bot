from risk.daily_limit import DailyRiskManager

risk = DailyRiskManager(max_daily_loss=100)

risk.add_trade(-25)
risk.add_trade(-30)
risk.add_trade(-60)

print(risk.status())