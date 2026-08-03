from pandas import DataFrame
from metadrader5.mt5_connect import MT5Trader, Position, constants
from bots.shared import apply_formulas
from config.config import Config
from execution.trade_executor import TradeExecutor
from monitoring.trade_monitor import TradeMonitor
from risk.risk_analysis import RiskAnalysis
from strategy.ema_rsi_atr_strategy import EMARSIATRStrategy
from datetime import datetime, timedelta

import time
import constants

class LongTermBot:
    def __init__(self):
        mt5 = MT5Trader(bot_id=5000)
        config = Config()
        df = mt5.get_mt5_candles(
            timeframe=config.timeframe,
            symbol= config.symbol,
            num_candles=300
        )
        self.df = apply_formulas(df=df, config=config)

        self.strategy = EMARSIATRStrategy(config)
        self.executor = TradeExecutor() # Not needed
        self.monitor = TradeMonitor(config=config)
        self.config = config
        self.mt5 = mt5

        self.balance = config.account_balance

        self.active_position = None

        self.trade_history = []

    def start(self):
        self.run(self.df)


    def sleep_seconds(self):
        BUFFER_SECONDS = 5
        now = datetime.now()

        next_hour = (
            now.replace(minute=0, second=0, microsecond=0)
            + timedelta(hours=1)
        )

        return (next_hour - now).total_seconds() + BUFFER_SECONDS

    def run(self, initial_df: DataFrame):
        df = initial_df
        positions = self.mt5.get_positions()

        if (len(positions) > 0):
            pos = positions[0]
            signal = constants.BUY

            if pos.type == 1:
                signal = constants.SELL
            
            self.active_position = Position(
                signal= signal,
                entry_price=pos.price_open,
                stop_loss=pos.sl,
                take_profit=pos.tp,
                lot_size=pos.volume,
                ticket=pos.ticket,
                type=pos.type
            )

        while True:
            print(f"SLEEPING FOR {self.sleep_seconds()}")
            time.sleep(self.sleep_seconds())

            # Checks whether market is OPEN or CLOSED
            market_status = self.mt5.market_status(self.config.symbol)

            if (market_status == constants.CLOSED_STATUS):
                continue


            new_candle = self.mt5.get_mt5_candles(
                timeframe=self.config.timeframe,
                symbol= self.config.symbol,
            )

            current_df = apply_formulas(
                df=self.mt5.add_new_df(
                    df=df,
                    new_entry=new_candle
                ),
                config=self.config
            )

            current_candle = current_df.iloc[-1]

            # ---- 1. monitor active trade ----
            if self.active_position:
                self.monitor.check_position(
                    self.active_position,
                    current_candle
                )

                # position closed?
                if self.active_position.status == constants.CLOSED_STATUS:
                    self.mt5.close_position(position=self.active_position, symbol=self.config.symbol)
                    self.balance = self.mt5.get_mt5_account_info().balance

                #         if (i%730 == 0):
                #             if (self.balance > self.original_balance):
                #                 self.profit += self.balance - self.original_balance
                #                 self.balance = self.original_balance
                    

                    self.trade_history.append(
                        self.active_position
                    )

                    print(
                        f"TRADE CLOSED | "
                        f"Profit: {self.active_position.profit} | "
                        f"Balance: {round(self.balance, 2)}"
                    )

                    self.active_position = None

            # # ---- 2. only enter if no open trade ----
            if not self.active_position:
                signal = self.strategy.generate_signal(
                    current_df
                )

                if signal in [constants.BUY, constants.SELL]:
                    current_balance = self.mt5.get_mt5_account_info().balance
                    self.config.update(account_balance=current_balance)

                    risk_analysis = RiskAnalysis(
                        current_df,
                        self.config,
                        signal
                    )

                    result = self.mt5.create_trade(
                        risk_analysis=risk_analysis,
                        signal=signal
                    )
                    
                    if (result == constants.TRADE_SUCCEED):
                        pos = self.mt5.get_positions()[0]

                        position = Position(
                            signal=signal,
                            entry_price=pos.price_open,
                            stop_loss=pos.sl,
                            take_profit=pos.tp,
                            lot_size=pos.volume,
                            ticket=pos.ticket,
                            type=pos.type
                        )

                        self.active_position = position

                        print(
                            f"{signal} opened at "
                            f"{position.entry_price}"
                            f" with {position.lot_size} lotsize"
                        )
                    else:
                        self.active_position = None
                        print(
                            f"FAILED TO PLACE {signal} ORDER"
                            "MT5 Last Error"
                        )
                        self.mt5.last_error()


            df = current_df.tail(300)
            
        # return {
        #     "final_balance": float(round(self.balance, 2)),
        #     "trades": len(self.trade_history),
        #     "gross profit": float(round(self.profit, 2)),
        #     # "net profit": float(round(self.profit - self.calculate_commission(position.lot_size), 2))
        # }