from config import default
import constants
from risk.risk_analysis import RiskAnalysis

class Position:

    def __init__(
        self,
        signal,
        entry_price,
        stop_loss,
        take_profit,
        lot_size,
        ticket=0, # Only MT5 positions requires it
        type=0 # Only MT5 positions requires it (0=Buy, 1=Sell)
    ):
        # self.risk_analysis = risk_analysis
        self.signal = signal

        self.entry_price = entry_price
        self.stop_loss = stop_loss
        self.take_profit = take_profit
        self.lot_size = lot_size
        self.ticket = ticket
        self.type = type

        self.status = constants.OPEN_STATUS

        self.exit_price = None
        self.profit = 0

    # def apply_exit_price(self, price, trade_type, pip_index):

    #     spread_price = default.DEFAULT_SPREAD_PIPS * pip_index

    #     if trade_type == constants.BUY:
    #         # sell back at bid
    #         return price - spread_price

    #     elif trade_type == constants.SELL:
    #         # buy back at ask
    #         return price + spread_price

    #     return price

    def close(self, exit_price, profit):
        self.status = constants.CLOSED_STATUS
        self.exit_price = exit_price
        self.profit = profit