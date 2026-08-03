from data.data_engine_generator import SyntheticForexEngine


engine = SyntheticForexEngine(
    start_price=1.1730,
    volatility=0.0008,
    trend_strength=0.00015,
    seed=42
)

for i in range(10):
    engine.generate_dataset(filename=f"data/FX_Sample_Data{i}.csv", rows=100000)