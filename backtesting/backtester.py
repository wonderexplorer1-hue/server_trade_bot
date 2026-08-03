from config import default
import constants
import numpy as np
import random
from strategy.ema_rsi_atr_strategy import EMARSIATRStrategy
from risk.risk_analysis import RiskAnalysis
from execution.trade_executor import TradeExecutor
from monitoring.trade_monitor import TradeMonitor


class Backtester:

    def __init__(self, config):

        self.config = config

        self.strategy = EMARSIATRStrategy(config)
        self.executor = TradeExecutor()
        self.monitor = TradeMonitor(config)

        self.original_balance = config.account_balance

        self.balance = config.account_balance

        self.active_position = None

        self.trade_history = []

        self.profit = 0

    def calculate_commission(self, lot_size):
        return lot_size * default.DEFAULT_COMMISSION_PER_LOT
        

    def _get_variable_spread(self, current_candle):
        """
        Simulates a variable spread in pips/points based on market conditions.
        Adjust the base_spread and volatility factors depending on your broker.
        """
        # 1. Base spread for EURUSD (e.g., typically around 0.00010 or 1.0 pip)
        base_spread = 0.00010 
        
        # 2. Add random market noise using a normal distribution
        # This simulates minor, random second-by-second fluctuations
        noise = np.random.normal(loc=0.0, scale=0.00003) 
        
        # 3. Simulate Time-of-Day widening (The Forex "Rollover" effect)
        # Spreads skyrocket between 4:59 PM and 5:15 PM EST (21:00 - 22:00 UTC usually)
        # If your dataframe has a datetime index, you can check the hour:
        try:
            candle_hour = current_candle.name.hour # Assumes datetime index
            if candle_hour == 17 or candle_hour == 22: # Adjust based on your DF timezone
                rollover_multiplier = random.uniform(3.0, 5.0) # Spreads widen 3x to 5x
                return (base_spread * rollover_multiplier) + abs(noise)
        except AttributeError:
            pass # Fallback if dataframe doesn't have datetime index

        # Ensure spread never drops below a realistic minimum broker spread
        return max(0.00006, base_spread + noise)

    def run(self, df):
        # start AFTER indicators stabilize
        start_index = self.config.ema_slow + 10


        for i in range(start_index, len(df)):
            # simulate market history up to current candle
            current_df = df.iloc[:i + 1]

            current_candle = df.iloc[i]

            # ---- 1. monitor active trade ----
            if self.active_position:
                self.monitor.check_position(
                    self.active_position,
                    current_candle
                )

                # position closed?
                if self.active_position.status == constants.CLOSED_STATUS:

                    self.balance += self.active_position.profit

                    if (i%730 == 0):
                        if (self.balance > self.original_balance):
                            self.profit += self.balance - self.original_balance
                            self.balance = self.original_balance
                        
                    

                    # if (i%730 == 0):
                    #     self.balance += 100
                    

                    self.trade_history.append(
                        self.active_position
                    )

                    print(
                        f"TRADE CLOSED | "
                        f"Profit: {self.active_position.profit} | "
                        f"Balance: {round(self.balance, 2)}"
                    )

                    self.active_position = None

            # ---- 2. only enter if no open trade ----
            if not self.active_position:
                signal = self.strategy.generate_signal(
                    current_df
                )

                if signal in [constants.BUY, constants.SELL]:

                    position = self.executor.create_trade(
                        current_df,
                        self.config,
                        signal
                    )

                    self.active_position = position

                    print(
                        f"{signal} opened at "
                        f"{position.entry_price}"
                        f" with {position.lot_size} lotsize"
                    )

        return {
            "final_balance": float(round(self.balance, 2)),
            "trades": len(self.trade_history),
            "gross profit": float(round(self.profit, 2)),
            # "net profit": float(round(self.profit - self.calculate_commission(position.lot_size), 2))
        }