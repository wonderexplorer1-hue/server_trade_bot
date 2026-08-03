import constants
from risk.risk_manager import RiskManager
from config.config import Config

class RiskAnalysis:
    def __init__(self, df, config: Config, signal):

        __risk = RiskManager(config)
        # gets the current ATR based on the most recent candle
        __latest = df.iloc[-1]
        __entry_price = __latest[constants.CLOSE]
        __atr = __latest[constants.ATR]

        # converts the ATR to the pip amount -> this is the average pip/hour change
        
        self.__stop_loss_distance = __atr * config.loss_buffer_atr
        self.__take_profit_distance = __atr * config.gain_buffer_atr

        __stop_loss_pips = self.__stop_loss_distance / config.pip_index

        self.config = config
        self.signal = signal

        self.lot_size = __risk.calculate_lot_size(__stop_loss_pips)
        self.entry_price = __entry_price

        self.__take_profit = 0
        self.__stop_loss = 0
        
        self.__calculate_trade_levels()
    
    def __calculate_trade_levels(self):
        match self.signal:
            case constants.BUY:
                stop_loss = self.entry_price - self.__stop_loss_distance
                take_profit = self.entry_price + self.__take_profit_distance

                self.__set_stop_loss(round(stop_loss, 5))
                self.__set_take_profit(round(take_profit, 5))
            
            case constants.SELL:

                stop_loss = self.entry_price + self.__stop_loss_distance
                take_profit = self.entry_price - self.__take_profit_distance

                self.__set_stop_loss(round(stop_loss, 5))
                self.__set_take_profit(round(take_profit, 5))

    def __set_stop_loss(self, val):
        self.__stop_loss = val
        
    @property
    def stop_loss(self):
        return self.__stop_loss
    
    def __set_take_profit(self, val):
        self.__take_profit = val
        
    @property
    def take_profit(self):
        return self.__take_profit