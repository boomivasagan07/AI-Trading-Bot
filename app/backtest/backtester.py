from strategy.signal import generate_signal


class Backtester:

    def run(self, dataframe):

        signals = []

        for i in range(50, len(dataframe)):

            df = dataframe.iloc[: i + 1]

            signal = generate_signal(df)

            signals.append(signal)

        return signals