from config import default
from utils.data_loader import load_symbol_data

class Config:
    def __init__(self, 
        # Market settings
        symbol = default.DEFAULT_SYMBOL,
        timeframe = default.DEFAULT_TIMEFRAME,

        # Strategy settings
        ema_fast = default.DEFAULT_EMA_FAST,
        ema_slow = default.DEFAULT_EMA_SLOW,

        rsi_buy = default.DEFAULT_RSI_BUY,
        rsi_sell = default.DEFAULT_RSI_SELL,
        rsi_length = default.DEFAULT_RSI_LENGTH,

        # Volatility
        atr_length = default.DEFAULT_ATR_LENGTH,
        atr_min = default.DEFAULT_ATR_MIN,

        # Risk
        risk_percent = default.DEFAULT_RISK_PERCENT,
        account_balance = default.DEFAULT_ACCOUNT_BALANCE,

        # Analysis specifics
        loss_buffer_atr = default.DEFAULT_LOSS_BUFFER_ATR, # multiplies with the atr pip amount
        gain_buffer_atr = default.DEFAULT_GAIN_BUFFER_ATR, # multiplies with the atr pip amount       
    ):

        # Market settings
        self.symbol = symbol
        self.timeframe = timeframe

        # Strategy settings
        self.ema_fast = ema_fast
        self.ema_slow = ema_slow

        self.rsi_buy = rsi_buy
        self.rsi_sell = rsi_sell
        self.rsi_length = rsi_length

        # Volatility
        self.atr_length = atr_length
        self.atr_min = atr_min

        # Risk
        self.risk_percent = risk_percent
        self.account_balance = account_balance

        # Analysis specifics
        self.loss_buffer_atr = loss_buffer_atr # multiplies with the atr pip amount
        self.gain_buffer_atr = gain_buffer_atr # multiplies with the atr pip amount
        # Inintialize SYMBOL specific information
        self.__pip_index = 0
        self.__pip_per_std_lot_val_in_usd = 0

        self.__set_symbol_values()

    # Update initial values 
    def update(self, **kwargs):
        for key, value in kwargs.items():
            setattr(self, key, value)

            # if the symbol is updated, also update the pip per 1 standar value
            if (key == "symbol"):
                self.__set_symbol_values()

    # Inintialize SYMBOL specific information
    def __set_symbol_values(self):
        data = load_symbol_data(self.symbol)

        self.__set_pip_index(data["pip_index"])
        self.__set_pip_per_lot_val(data["pip_per_std_lot_val_in_usd"])

    def __set_pip_per_lot_val(self, val):
        self.__pip_per_std_lot_val_in_usd = val

    @property
    def pip_per_lot_val(self):
        return self.__pip_per_std_lot_val_in_usd
    

    def __set_pip_index(self, val):
        self.__pip_index = val
        
    @property
    def pip_index(self):
        return self.__pip_index