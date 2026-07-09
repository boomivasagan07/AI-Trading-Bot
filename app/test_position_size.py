from risk.position_size import PositionSizer

ps = PositionSizer()

lot = ps.calculate(
    balance=1000,
    risk_percent=1,
    stop_loss_pips=20
)

print("Recommended Lot Size :", lot)