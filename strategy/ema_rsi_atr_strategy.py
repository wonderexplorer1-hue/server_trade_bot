import constants
from config.config import Config

class EMARSIATRStrategy:

    def __init__(self, config: Config):
        self.config = config

    def generate_signal(self, df):
        """
        Takes full dataframe but only uses the latest row.
        Returns: BUY / SELL / HOLD
        """

        latest = df.iloc[-1]

        ema_fast = latest[f"{constants.EMA}{self.config.ema_fast}"]
        ema_slow = latest[f"{constants.EMA}{self.config.ema_slow}"]
        rsi = latest[constants.RSI]
        atr = latest[constants.ATR]

        # ---- 1. Trend filter ----
        bullish_trend = ema_fast > ema_slow
        bearish_trend = ema_fast < ema_slow

        # ---- 2. Momentum filter ----
        bullish_momentum = rsi > self.config.rsi_buy
        bearish_momentum = rsi < self.config.rsi_sell

        # ---- 3. Volatility filter ----
        valid_volatility = atr > self.config.atr_min

        # ---- BUY condition ----
        if bullish_trend and bullish_momentum and valid_volatility:
            return constants.BUY

        # ---- SELL condition ----
        if bearish_trend and bearish_momentum and valid_volatility:
            return constants.SELL

        return constants.HOLD