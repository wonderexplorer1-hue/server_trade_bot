import pandas as pd
import json
from pathlib import Path

# ============= Data Loaders for BackTestiong Data ==============
def load_data(path="../data/EURUSD_1H.csv"):
    df = pd.read_csv(path)

    # Ensure correct column names
    df.columns = [col.capitalize() for col in df.columns]

    return df

def load_symbols_data():
    BASE_DIR = Path(__file__).resolve().parent.parent
    file_path = BASE_DIR / "data" / "SYMBOLS.json"
    with open(file_path, "r") as file:
        data = json.load(file)

    return data

def load_symbol_data(symbol):
    data = load_symbols_data()
    return data[symbol]

# ==========================================================================
# ======================= MT5 Data Loaders =================================
# def load_mt5_data(
#     symbol = "EURUSD",
#     timeframe = "H1",
#     num_candles = 1 
# ):
#     return get_mt5_candles(symbol, timeframe, num_candles)



