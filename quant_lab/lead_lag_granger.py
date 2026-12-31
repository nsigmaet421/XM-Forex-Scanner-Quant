from datetime import datetime
import numpy as np
import pandas as pd
from scipy.stats import f as f_dist
import MetaTrader5 as mt5

UNIVERSO_GRANGER = ["GOLD#", "BTCUSD#", "ETHUSD#", "US100Cash#", "US500Cash#", "US30Cash#", "OILCash#", "USDJPY#", "EURUSD#"]

def granger_f_test(y: np.ndarray, x: np.ndarray, lag: int = 1) -> float:
    n = len(y) - lag
    Y = y[lag:]
    X_r = np.column_stack([np.ones(n)] + [y[lag - k : len(y) - k] for k in range(1, lag + 1)])
    beta_r, _, _, _ = np.linalg.lstsq(X_r, Y, rcond=None)
    rss_r = float(np.sum((Y - X_r @ beta_r) ** 2))

    X_u = np.column_stack([X_r] + [x[lag - k : len(x) - k] for k in range(1, lag + 1)])
    beta_u, _, _, _ = np.linalg.lstsq(X_u, Y, rcond=None)
    rss_u = float(np.sum((Y - X_u @ beta_u) ** 2))

    df1 = lag
    df2 = n - X_u.shape[1]
    if rss_u <= 1e-16 or df2 <= 0:
        return 1.0
    f_stat = ((rss_r - rss_u) / df1) / (rss_u / df2)
    return float(1.0 - f_dist.cdf(max(f_stat, 0.0), df1, df2))

def metrologia_granger() -> bool:
    rng = np.random.default_rng(2026)
    x_syn = rng.normal(0, 1, 300)
    y_syn = np.zeros(300)
    for t in range(1, 300):
        y_syn[t] = 0.45 * x_syn[t - 1] + rng.normal(0, 0.8)
    return bool(granger_f_test(y_syn, x_syn, lag=1) < 0.01)

def main() -> None:
    if not metrologia_granger():
        print("[FALLO METROLOGIA RAM] Granger no supero la calibracion.")
        return

    if not mt5.initialize():
        print("[ERROR] Abre MetaTrader 5 antes de ejecutar lead_lag_granger.")
        return

    rets = {}
    for s in UNIVERSO_GRANGER:
        if mt5.symbol_info(s):
            mt5.symbol_select(s, True)
            r = mt5.copy_rates_from_pos(s, mt5.TIMEFRAME_M15, 0, 350)
            if r is not None and len(r) > 200:
                df = pd.DataFrame(r[:-1]).set_index("time")
                rets[s] = np.log(df["close"] / df["close"].shift(1)).dropna()
    mt5.shutdown()

    df_m15 = pd.DataFrame(rets).dropna().tail(250)
    hallazgos = []
    for lider in df_m15.columns:
        for rezagado in df_m15.columns:
            if lider == rezagado:
                continue
            for lag in (1, 2):
                pval = granger_f_test(df_m15[rezagado].values, df_m15[lider].values, lag=lag)
                if pval < 0.025:
                    corr_lag = float(np.corrcoef(df_m15[lider].iloc[:-lag], df_m15[rezagado].iloc[lag:])[0, 1])
                    hallazgos.append((pval, lider, rezagado, lag * 15, corr_lag))

    hallazgos.sort()
    print("=" * 98)
    print(f" QUANT LAB — CAUSALIDAD DE GRANGER & LEAD-LAG INTER-MERCADO (M15) | {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f" Metrologia RAM: PASS | Muestra: {len(df_m15)} velas M15 sincronizadas | Umbral: p < 0.025")
    print("=" * 98)
    if not hallazgos:
        print("  * Sin transmision rezagada significativa en la ventana actual (mercados sincronizados o en ruido).")
    else:
        for pval, lid, rez, mins, cr in hallazgos[:10]:
            print(f"  * {lid:<11} ---> lidera a {rez:<11} | Rezago: {mins:2d} min | Corr_Lag={cr:+.2f} | p-val={pval:.4f}")
    print("=" * 98)

if __name__ == "__main__":
    main()
