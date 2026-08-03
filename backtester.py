from execution.trade_executor import TradeExecutor
from utils.data_loader import load_data, apply_formulas
from indicators.indicators import Indicators
from config.config import Config
from strategy.ema_rsi_atr_strategy import EMARSIATRStrategy
from risk.risk_analysis import RiskAnalysis
import constants
from backtesting.backtester import Backtester


def backtester_main():

    # 1. Load config
    config = Config()

    # 2. Load data
    # df = load_data("data/EURUSD_1H.csv")
    df = load_data("data/FX_Sample_Data0.csv")

    # 3. Add indicators (using config values)
    df = apply_formulas(df, config)

    # 4. Strategy engine
    # strategy = EMARSIATRStrategy(config)


    # signal = strategy.generate_signal(df)

    # if (signal == constants.BUY or signal == constants.SELL):
    #     risk_analysis = RiskAnalysis(df, config, signal)
    #     executor = TradeExecutor(config)
    #     executor.create_trade(risk_analysis)

    # backtest
    backtester = Backtester(config)

    results = backtester.run(df)

    print("\nFINAL RESULTS")
    print(results)


    # print("LATEST SIGNAL:", signal)
    # print("CONFIG VAL:", config.get_pip_index)



backtester_main()