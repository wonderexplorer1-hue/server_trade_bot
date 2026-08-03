from models.position import Position
from risk.risk_analysis import RiskAnalysis

class TradeExecutor:
    # def __init__(self, config):
        # self.config = config

    def create_trade(
            self, 
            current_df,
            config,
            signal
        ):

        # --- ATR based SL/TP ---
        # stop_loss_distance = atr * 2
        # take_profit_distance = atr * 4

        # if signal == "BUY":

        #     stop_loss = entry_price - stop_loss_distance
        #     take_profit = entry_price + take_profit_distance

        # elif signal == "SELL":

        #     stop_loss = entry_price + stop_loss_distance
        #     take_profit = entry_price - take_profit_distance

        # else:
        #     return None

        risk_analysis = RiskAnalysis(
            current_df,
            config,
            signal
        )  
            # continue from here
        position = Position(
            signal=risk_analysis.signal,
            entry_price=risk_analysis.entry_price,
            stop_loss=risk_analysis.stop_loss,
            take_profit=risk_analysis.take_profit,
            lot_size=risk_analysis.lot_size
        )

        return position
