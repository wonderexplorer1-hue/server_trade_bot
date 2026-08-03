"""CONSTANT VARIABLES"""

# Maximum and minimum lotsize allowed to be trade for Forex
MAX_LOTSIZE = 1.0
MIN_LOTSIZE = 0.01

# Signal constants
BUY = "BUY"
SELL = "SELL"
HOLD = "HOLD"

# Indicators constants
EMA = "EMA"
RSI = "RSI"
ATR = "ATR"
HIGH = "high"
LOW = "low"
CLOSE = "close"
TIME = "time"
OPEN = "open"
VOLUME = "tick_volume"

# Trade Status
OPEN_STATUS = "OPEN"
CLOSED_STATUS = "CLOSED"

# Trade Option Names
DAY_TRADER="DAY_TRADER"
LONG_TRADER="LONG_TRADER"
BACKTESTER="BACKTESTER"

BOT_LISTS = [DAY_TRADER, LONG_TRADER]
TRADE_FAIL = "TRADE_FAIL"
TRADE_SUCCEED = "TRADE_SUCCEED"