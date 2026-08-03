# SymbolInfo(custom=False, chart_mode=0, select=True, visible=True, session_deals=0, session_buy_orders=
# 0, session_sell_orders=0, volume=0, volumehigh=0, volumelow=0, time=1782155791, digits=5, spread=1, spread_float=T
# rue, ticks_bookdepth=32, trade_calc_mode=0, trade_mode=4, start_time=0, expiration_time=0, trade_stops_level=0, tr
# ade_freeze_level=0, trade_exemode=2, swap_mode=1, swap_rollover3days=3, margin_hedged_use_leg=False, expiration_mo
# de=15, filling_mode=1, order_mode=127, order_gtc_mode=0, option_mode=0, option_right=0, bid=1.14279, bidhigh=1.147
# 38, bidlow=1.14257, ask=1.1428, askhigh=1.1474, asklow=1.14257, last=0.0, lasthigh=0.0, lastlow=0.0, volume_real=0
# .0, volumehigh_real=0.0, volumelow_real=0.0, option_strike=0.0, point=1e-05, trade_tick_value=1.0, trade_tick_valu
# e_profit=1.0, trade_tick_value_loss=1.0, trade_tick_size=1e-05, trade_contract_size=100000.0, trade_accrued_intere
# st=0.0, trade_face_value=0.0, trade_liquidity_rate=0.0, volume_min=0.01, volume_max=500.0, volume_step=0.01, volum
# e_limit=0.0, swap_long=-0.7, swap_short=-1.0, margin_initial=0.0, margin_maintenance=0.0, session_volume=0.0, sess
# ion_turnover=0.0, session_interest=0.0, session_buy_orders_volume=0.0, session_sell_orders_volume=0.0, session_ope
# n=1.14519, session_close=1.1465, session_aw=0.0, session_price_settlement=0.0, session_price_limit_min=0.0, sessio
# n_price_limit_max=0.0, margin_hedged=100000.0, price_change=-0.3236, price_volatility=0.0, price_theoretical=0.0, 
# price_greeks_delta=0.0, price_greeks_theta=0.0, price_greeks_gamma=0.0, price_greeks_vega=0.0, price_greeks_rho=0.
# 0, price_greeks_omega=0.0, price_sensitivity=0.0, basis='', category='', currency_base='EUR', currency_profit='USD
# ', currency_margin='EUR', bank='', description='Euro vs US Dollar', exchange='XCCY', formula='', isin='', name='EU
# RUSD', page='https://www.mql5.com/en/quotes/currencies/eurusd', path='Forex\\EURUSD')
    # # 1. Load config
    # config = Config()

    # # 2. Load data
    # # df = load_data("data/EURUSD_1H.csv")
    # df = load_data("data/FX_Sample_Data0.csv")

    # # 3. Add indicators (using config values)
    # df = Indicators.add_ema(df, config.ema_fast)
    # df = Indicators.add_ema(df, config.ema_slow)
    # df = Indicators.add_rsi(df, config.rsi_length)
    # df = Indicators.add_atr(df, config.atr_length)

    # # 4. Strategy engine
    # # strategy = EMARSIATRStrategy(config)


    # # signal = strategy.generate_signal(df)

    # # if (signal == constants.BUY or signal == constants.SELL):
    # #     risk_analysis = RiskAnalysis(df, config, signal)
    # #     executor = TradeExecutor(config)
    # #     executor.create_trade(risk_analysis)

    # # backtest
    # backtester = Backtester(config)

    # results = backtester.run(df)

    # print("\nFINAL RESULTS")
    # print(results)


    # # print("LATEST SIGNAL:", signal)
    # # print("CONFIG VAL:", config.get_pip_index)

from indicators.indicators import Indicators
from config.config import Config

def apply_formulas(df, config: Config):
    df = Indicators.add_ema(df, config.ema_fast)
    df = Indicators.add_ema(df, config.ema_slow)
    df = Indicators.add_rsi(df, config.rsi_length)
    df = Indicators.add_atr(df, config.atr_length)

    return df
