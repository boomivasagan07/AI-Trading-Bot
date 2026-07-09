class PositionSizer:

    def calculate(
        self,
        balance,
        risk_percent,
        stop_loss_pips,
        pip_value=1
    ):

        risk_amount = balance * (risk_percent / 100)

        lot_size = risk_amount / (stop_loss_pips * pip_value)

        return round(lot_size, 2)