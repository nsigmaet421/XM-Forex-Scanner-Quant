"""
Paso 2 (Aislado): Features Condicionales de Regimen Intradia en M1.
Condiciona por:
  1. Sesion UTC: Asia (00-07), Londres (07-12), NY (12-17), NY Close (17-21), Off-Hours (21-24)
  2. Quintil causal de volatilidad realizada (rv_60_quintile: 1 a 5)
  3. Regimen de tendencia ADX intradia (adx_m1 > 25 vs < 20)
100% aislado: NO modifica hft_stochastic.py, decide.py ni ningun archivo existente.
"""
import numpy as np
import pandas as pd

REGIME_COLS = [
    "sess_asia", "sess_london", "sess_ny", "sess_ny_close",
    "rv60_quintile", "adx_m1", "is_trending_m1"
]

def add_regime_features(df_m1):
    d = df_m1.copy()
    dt = pd.to_datetime(d["datetime"], utc=True)
    hr = dt.dt.hour

    # 1. One-hot de sesion UTC (causal)
    d["sess_asia"] = ((hr >= 0) & (hr < 7)).astype(float)
    d["sess_london"] = ((hr >= 7) & (hr < 12)).astype(float)
    d["sess_ny"] = ((hr >= 12) & (hr < 17)).astype(float)
    d["sess_ny_close"] = ((hr >= 17) & (hr < 21)).astype(float)

    # 2. Quintil causal de volatilidad realizada a 60m (ventana movil 1440m = 1 dia)
    cl = d["close"].astype(float)
    hi = d["high"].astype(float)
    lo = d["low"].astype(float)
    ret = np.log(cl / cl.shift(1)).fillna(0.0)
    rv60 = ret.rolling(60).std().fillna(1e-6)
    d["rv60_quintile"] = np.ceil(rv60.rolling(1440, min_periods=120).rank(pct=True).fillna(0.5) * 5.0).clip(1.0, 5.0)

    # 3. ADX intradia causal (14 periodos M1)
    up_move = hi.diff()
    dn_move = -lo.diff()
    plus_dm = np.where((up_move > dn_move) & (up_move > 0), up_move, 0.0)
    minus_dm = np.where((dn_move > up_move) & (dn_move > 0), dn_move, 0.0)
    tr = np.maximum(hi - lo, np.maximum((hi - cl.shift(1)).abs(), (lo - cl.shift(1)).abs())).replace(0.0, 1e-8)

    atr14 = pd.Series(tr).rolling(14).mean().bfill().replace(0.0, 1e-8)
    plus_di = 100.0 * (pd.Series(plus_dm).rolling(14).mean().fillna(0.0) / atr14)
    minus_di = 100.0 * (pd.Series(minus_dm).rolling(14).mean().fillna(0.0) / atr14)
    dx = (100.0 * (plus_di - minus_di).abs() / (plus_di + minus_di).replace(0.0, 1e-8)).fillna(0.0)
    adx = dx.rolling(14).mean().fillna(20.0)

    d["adx_m1"] = adx
    d["is_trending_m1"] = (adx > 25.0).astype(float)
    return d
