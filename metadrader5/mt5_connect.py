import MetaTrader5 as mt5
import pandas as pd
import constants
from risk.risk_analysis import RiskAnalysis
from datetime import datetime, timezone
from models.position import Position

class MT5Trader:
    def __init__(self, bot_id, deviation=20):
        self.bot_id = bot_id
        self.deviation = deviation
        if not mt5.initialize():
            print("Failed to initialize MT5")
            print(mt5.last_error())
            quit()

    def add_new_df(self, df, new_entry):
        return pd.concat([df, new_entry], ignore_index=True)

    def get_mt5_candles(self, symbol,timeframe,num_candles=1):
        mt5_time_frame = mt5.TIMEFRAME_H1

        match(timeframe):
            case "H1":
                mt5_time_frame = mt5.TIMEFRAME_H1
            case _:
                pass

        
        # Get latest candles
        rates = mt5.copy_rates_from_pos(
            symbol,
            mt5_time_frame,
            1,
            num_candles
        )

        if rates is None:
            print("Failed to retrieve data")
            print(mt5.last_error())
            quit()

        # Convert to DataFrame
        df = pd.DataFrame(rates)

        # Convert timestamp
        df[constants.TIME] = pd.to_datetime(df[constants.TIME], unit='s')

        return df[[constants.TIME, constants.OPEN, constants.HIGH, constants.LOW, constants.CLOSE, constants.VOLUME]]


    def get_mt5_account_info(self):
        return mt5.account_info()



    def create_trade(
        self, 
        signal,
        risk_analysis: RiskAnalysis
    ):
        if (signal == constants.BUY):
            return self.__mt5_buy_trade(
                symbol=risk_analysis.config.symbol,
                lot=risk_analysis.lot_size,
                stop_loss=risk_analysis.stop_loss,
                take_profit=risk_analysis.take_profit
            )
        elif (signal == constants.SELL):
            return self.__mt5_sell_trade(
                symbol=risk_analysis.config.symbol,
                lot=risk_analysis.lot_size,
                stop_loss=risk_analysis.stop_loss,
                take_profit=risk_analysis.take_profit
            )
        else:
            print(risk_analysis.take_profit)
            print(risk_analysis.stop_loss)

    def __mt5_buy_trade(
        self,
        symbol,
        lot,
        stop_loss,
        take_profit
    ):
        tick = mt5.symbol_info_tick(symbol)

        request = {
            "action": mt5.TRADE_ACTION_DEAL,
            "symbol": symbol,
            "volume": lot,
            "type": mt5.ORDER_TYPE_BUY,
            "price": tick.ask,

            "sl": stop_loss,
            "tp": take_profit,

            "deviation": self.deviation,
            "magic": self.bot_id, #BOT ID
            "comment": constants.BUY,

            "type_time": mt5.ORDER_TIME_GTC,
            # "type_filling": mt5.ORDER_FILLING_IOC,
        }

        result = mt5.order_send(request)

        if result == None or result.retcode != mt5.TRADE_RETCODE_DONE:
            return constants.TRADE_FAIL
        
        else:
            return constants.TRADE_SUCCEED

    def __mt5_sell_trade(
        self,
        symbol,
        lot,
        stop_loss,
        take_profit
    ):
        tick = mt5.symbol_info_tick(symbol)

        request = {
            "action": mt5.TRADE_ACTION_DEAL,
            "symbol": symbol,
            "volume": lot,
            "type": mt5.ORDER_TYPE_SELL,
            "price": tick.bid,

            "sl": stop_loss,
            "tp": take_profit,

            "deviation": self.deviation,
            "magic": self.bot_id, #BOT ID
            "comment": constants.SELL,

            "type_time": mt5.ORDER_TIME_GTC,
            # "type_filling": mt5.ORDER_FILLING_IOC,ORDER_FILLING_IOC
        }

        result = mt5.order_send(request)

        if result == None or result.retcode != mt5.TRADE_RETCODE_DONE:
            return constants.TRADE_FAIL
        else:
            return constants.TRADE_SUCCEED

    def close_position(self, position: Position, symbol):
        tick = mt5.symbol_info_tick(symbol)

        close_request = {
            "action": mt5.TRADE_ACTION_DEAL,
            "symbol": symbol,
            "volume": position.lot_size,
            "type": position.type,
            "position": position.ticket,
            "price": tick.bid,
            "deviation": self.deviation,
            "magic": self.bot_id,
            "comment": "Close Position",
        }

        result = mt5.order_send(close_request)

        if (result == None):
            print(self.last_error())
        else:
            print(f"CLOSED RESULT {result.comment}")


    def get_positions(self):
        return mt5.positions_get()
     
    
    def market_info(self, symbol):
        return mt5.symbol_info(symbol)
    
    def market_status(self, symbol):
        tick = mt5.symbol_info_tick(symbol)

        tick_time = datetime.fromtimestamp(tick.time, tz=timezone.utc)
        now = datetime.now(timezone.utc)

        seconds_old = (now - tick_time).total_seconds()

        if (seconds_old > 300):
            return constants.CLOSED_STATUS
        else:
            return constants.OPEN_STATUS
        
    def last_error(self):
        return mt5.last_error()