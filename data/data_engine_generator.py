import csv
import random
from datetime import datetime, timedelta
import constants


class SyntheticForexEngine:
    def __init__(
        self,
        start_price=1.1000,
        volatility=0.0015,
        trend_strength=0.0002,
        seed=None
    ):
        self.price = start_price
        self.volatility = volatility
        self.trend_strength = trend_strength
        self.time = datetime(2026, 1, 1, 0, 0)

        self.trend = random.choice([-1, 0, 1])  # bear / sideways / bull
        self.vol_cluster = 1.0

        if seed:
            random.seed(seed)

    def _update_regime(self):
        # occasionally change market regime
        if random.random() < 0.03:
            self.trend = random.choice([-1, 0, 1])

        # volatility clustering
        if random.random() < 0.1:
            self.vol_cluster = random.uniform(0.8, 2.5)

    def _news_event(self):
        # rare shock event
        if random.random() < 0.01:
            return random.uniform(-0.01, 0.01)
        return 0

    def generate_candle(self):
        self._update_regime()

        open_price = self.price

        trend_component = self.trend * self.trend_strength
        volatility_component = random.gauss(0, self.volatility * self.vol_cluster)
        news_component = self._news_event()

        # mean reversion pull
        mean_reversion = (1.1000 - self.price) * 0.00005

        change = trend_component + volatility_component + news_component + mean_reversion

        close_price = open_price + change

        high_price = max(open_price, close_price) + abs(random.gauss(0, self.volatility))
        low_price = min(open_price, close_price) - abs(random.gauss(0, self.volatility))

        # volume increases during volatility
        volume = int(2000 + (abs(change) * 500000) + random.randint(0, 1000))

        self.price = close_price
        self.time += timedelta(hours=1)

        return [
            self.time.strftime("%Y-%m-%d %H:%M"),
            round(open_price, 5),
            round(high_price, 5),
            round(low_price, 5),
            round(close_price, 5),
            volume
        ]

    def generate_dataset(self, filename="data/CSVs/synthetic_fx.csv", rows=1000):
        with open(filename, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([constants.TIME, constants.OPEN, constants.HIGH, constants.LOW, constants.CLOSE, constants.VOLUME])

            for _ in range(rows):
                writer.writerow(self.generate_candle())

        print(f"Generated {rows} rows → {filename}")


