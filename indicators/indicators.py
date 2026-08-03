import pandas as pd
import pandas_ta_classic as ta
import constants as constants


class Indicators:

    @staticmethod
    def add_ema(df: pd.DataFrame, length: int):
        df[f"{constants.EMA}{length}"] = ta.ema(df[constants.CLOSE], length=length)
        return df

    @staticmethod
    def add_rsi(df: pd.DataFrame, length: int):
        df[constants.RSI] = ta.rsi(df[constants.CLOSE], length=length)
        return df

    @staticmethod
    def add_atr(df: pd.DataFrame, length: int):
        df[constants.ATR] = ta.atr(
            high=df[constants.HIGH],
            low=df[constants.LOW],
            close=df[constants.CLOSE],
            length=length
        )
        return df