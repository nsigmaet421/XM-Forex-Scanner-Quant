"""
Paso 4 (Aislado): Volatilidad Rugosa RFSV (Rough Fractional Stochastic Volatility)
+ Ensemble con Ridge sobre M1 (Gatheral, Jaisson & Rosenbaum).
100% aislado: NO modifica hft_stochastic.py ni ningun archivo existente.
"""
import numpy as np
import pandas as pd

def compute_rough_vol_features(df_m1, hurst_rough=0.12, lags=(1, 2, 3, 5, 10, 15, 30, 60)):
    """
    Calcula caracteristicas de volatilidad rugosa (log-sigma y nucleo fraccionario)
    usando exclusivamente informacion causal pasada.
    """
    d = df_m1.copy()
    cl = d["close"].astype(float)
    pip = 0.01 if float(cl.iloc[-1]) > 20.0 else 0.0001
    ret_pips = cl.diff().fillna(0.0) / pip

    # Volatilidad realizada local (5m) y log-volatilidad
    rv5 = ret_pips.rolling(5).std().fillna(0.3).clip(lower=0.05)
    log_rv = np.log(rv5)
    d["rfsv_log_rv"] = log_rv

    # Nucleo fraccionario rugoso: suma ponderada de incrementos de log_rv con exponente (H - 0.5)
    alpha = hurst_rough - 0.5  # ~ -0.38 (memoria rugosa)
    weights = np.array([float(k) ** alpha for k in lags], dtype=float)
    weights /= weights.sum()

    rough_pred_log = np.zeros(len(d), dtype=float)
    lr_arr = log_rv.to_numpy(float)
    for idx_l, lag in enumerate(lags):
        shifted = np.roll(lr_arr, lag)
        shifted[:lag] = lr_arr[0]
        rough_pred_log += weights[idx_l] * shifted

    d["rfsv_pred_sd"] = np.exp(rough_pred_log)
    # Incremento rugoso reciente (variacion de log-volatilidad a escala corta)
    d["rfsv_rough_inc"] = (log_rv - log_rv.shift(5)).fillna(0.0)
    return d
