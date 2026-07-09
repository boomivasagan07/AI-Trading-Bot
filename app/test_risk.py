from risk.risk_manager import RiskManager

risk = RiskManager(balance=10000, risk_percent=1)

risk_amount = risk.calculate_risk_amount()
lot = risk.calculate_position_size(
    stop_loss_pips=100,
    pip_value=1
)
tp = risk.calculate_take_profit(
    stop_loss_pips=100
)

print("Risk Amount :", risk_amount)
print("Lot Size    :", lot)
print("Take Profit :", tp)