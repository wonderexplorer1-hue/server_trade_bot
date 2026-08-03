
from bots.bots import run_long_trader_bot

def parse_arg(bot_type):
    match bot_type:
        case 1:
            return
        case 2:
            run_long_trader_bot()
            return
        case 3:
            return