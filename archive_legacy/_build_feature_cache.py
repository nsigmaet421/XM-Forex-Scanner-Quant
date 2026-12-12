import numpy as np
import pandas as pd
from pathlib import Path
from xm_forex.hft_stochastic import build_hft_features
from xm_forex.microstructure_features import build_microstructure_features, MS_COLS

DATA_DIR = Path("data")
CACHE = DATA_DIR / "features_base_duka.parquet"

if CACHE.exists():
    print("Cache ya existe: " + str(CACHE) + " | " + format(CACHE.stat().st_size / 1e6, ".1f") + " MB")
    print("Nada que calcular. El test puede cargar directo.")
else:
    print("Calculando features base (esto tarda ~10-15 min la primera vez)...")
    files = sorted(DATA_DIR.glob("usdjpy-m1-bid-*.csv"))
    dfs = [pd.read_csv(f) for f in files]
    df = pd.concat(dfs, ignore_index=True)
    df["datetime"] = pd.to_datetime(df["timestamp"].astype("int64"), unit="ms", utc=True)
    df = df.drop_duplicates("datetime").sort_values("datetime").reset_index(drop=True)
    print("  Cargadas " + str(len(df)) + " velas")
    print("  Calculando features base (Hurst + entropia son lentas)...")
    base = build_hft_features(df)
    print("  Features base calculadas")
    print("  Calculando microestructura...")
    ms = build_microstructure_features(df)
    for col in MS_COLS:
        base[col] = ms[col].values
    base["datetime"] = df["datetime"].values
    base = base.dropna(subset=["sigma_15m"]).reset_index(drop=True)
    print("  Filas finales: " + str(len(base)))
    base.to_parquet(CACHE, index=False)
    print("Cache guardado: " + str(CACHE) + " | " + format(CACHE.stat().st_size / 1e6, ".1f") + " MB")
