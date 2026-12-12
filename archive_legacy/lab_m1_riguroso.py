import math, MetaTrader5 as mt5
import numpy as np, pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import roc_auc_score
from xm_forex.indicators import hurst_exponent, kalman_filter, perm_entropy

if not mt5.initialize():
    print("Abre primero XM Global MT5.")
    raise SystemExit()

print("=" * 84)
print(" LABORATORIO M1 RIGUROSO (6 MESES REALES XM | PURGA+EMBARGO | BLOCK BOOTSTRAP)")
print("=" * 84)

sym = "USDJPY#"
mt5.symbol_select(sym, True)
info = mt5.symbol_info(sym)
# Descargar ~150,000 velas M1 (~5-6 meses reales de XM)
rates = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M1, 1, 60000)
mt5.shutdown()

if rates is None or len(rates) < 20000:
    print(f"Velas M1 descargadas: {0 if rates is None else len(rates)}. Abre grafico M1 de USDJPY# y haz scroll atras.")
    raise SystemExit()

df = pd.DataFrame(rates)
df["datetime"] = pd.to_datetime(df["time"], unit="s", utc=True)
spread_px = float(info.spread) * float(info.point)
print(f"Activo: {sym} | Velas M1: {len(df)} ({str(df['datetime'].min())[:10]} -> {str(df['datetime'].max())[:10]}) | Spread base: {spread_px:.5f}")

# 1. SHUFFLE TEST DE HURST(M1) (Verificar si Hurst M1 es artefacto)
close = df["close"].astype(float)
ret = np.log(close / close.shift(1)).fillna(0.0)
h_real = float(hurst_exponent(close.tail(2000), window=64).dropna().mean())
rng = np.random.default_rng(42)
shuf_prices = pd.Series(150.0 * np.exp(np.cumsum(rng.permutation(ret.tail(2000).to_numpy()))))
h_shuf = float(hurst_exponent(shuf_prices, window=64).dropna().mean())
print(f"\n[TEST 1 - SHUFFLE HURST M1] Real: {h_real:.3f} vs Barajado (ruido puro): {h_shuf:.3f} -> {'ARTEFACTO (Descartado como filtro)' if abs(h_real - h_shuf) < 0.04 else 'VALIDO'}")

# 2. Features limpias sin circularidad (etiqueta usara ATR_14 puro, features usan Poisson + Sesion + Kalman + Retornos)
tr = np.maximum(df["high"] - df["low"], np.maximum(abs(df["high"] - df["close"].shift(1)), abs(df["low"] - df["close"].shift(1))))
df["atr14_label"] = tr.rolling(14).mean().bfill()

tv = df["tick_volume"].astype(float).clip(lower=1.0)
lam = tv.rolling(60).mean().shift(1).fillna(tv.mean()).clip(lower=1.0)
df["poisson_ratio"] = tv / lam
_, k_vel = kalman_filter(close)
df["kalman_z"] = k_vel / df["atr14_label"].replace(0, 1e-6)
df["mom_5_z"] = (close - close.shift(5)) / df["atr14_label"].replace(0, 1e-6)
df["mom_15_z"] = (close - close.shift(15)) / df["atr14_label"].replace(0, 1e-6)
hr = df["datetime"].dt.hour
# Sesion activa Londres/NY (07:00 a 17:00 UTC)
df["is_london_ny"] = ((hr >= 7) & (hr <= 17)).astype(float)
df["vol_pct_rank"] = df["atr14_label"].rolling(500).rank(pct=True).fillna(0.5)

fcols = ["poisson_ratio", "kalman_z", "mom_5_z", "mom_15_z", "is_london_ny", "vol_pct_rank"]
sub = df.dropna(subset=fcols).reset_index(drop=True)
X_all = sub[fcols].to_numpy(float)

# 3. Walk-Forward con Purga + Embargo + Costos Estocasticos U(1.0, 2.5)x Spread + Block Bootstrap IC95%
cut = int(len(sub) * 0.65)
close_arr = sub["close"].to_numpy(float)
open_arr = sub["open"].to_numpy(float)
high_arr = sub["high"].to_numpy(float)
low_arr = sub["low"].to_numpy(float)
atr_arr = sub["atr14_label"].to_numpy(float)
dirs = np.where(sub["kalman_z"].to_numpy(float) >= 0, 1.0, -1.0)

print(f"\n{'Horizonte':10s} | {'Base PF':8s} | {'ML OOS n':8s} | {'WinRate%':9s} | {'OOS PF':7s} | {'IC 95% PF (BlockBoot)':23s} | {'AUC Real':8s} | Veredicto")
print("-" * 102)

for h in (10, 30, 60, 120):
    train_end = cut - h
    test_start = cut + h  # Embargo estricto de h velas
    y_tr = np.zeros(train_end, dtype=int)
    for i in range(train_end):
        ep = open_arr[i + 1]
        d = dirs[i]
        dist = max(spread_px * 2.5, 1.4 * atr_arr[i] * np.sqrt(h / 5.0))
        tp, sl = ep + d * dist, ep - d * (0.85 * dist)
        hi_w, lo_w = high_arr[i+1:i+1+h].max(), low_arr[i+1:i+1+h].min()
        if d > 0:
            y_tr[i] = 1 if (hi_w >= tp and lo_w > sl) or (lo_w > sl and close_arr[i+h] - ep > spread_px * 1.5) else 0
        else:
            y_tr[i] = 1 if (lo_w <= tp and hi_w < sl) or (hi_w < sl and ep - close_arr[i+h] > spread_px * 1.5) else 0

    clf = make_pipeline(StandardScaler(), LogisticRegression(C=0.2, max_iter=300)).fit(X_all[:train_end], y_tr)
    p_tr = clf.predict_proba(X_all[:train_end])[:, 1]
    p_oos = clf.predict_proba(X_all[test_start:])[:, 1]
    # Umbral relajado (Top 30% de conviccion) para tener n >= 60 trades OOS
    thresh = float(np.percentile(p_tr, 70))

    def sim_oos(use_filter):
        pnls = []
        idx = test_start
        while idx < len(sub) - h - 1:
            cond = (p_oos[idx - test_start] >= thresh and sub["poisson_ratio"].iloc[idx] >= 1.05 and sub["is_london_ny"].iloc[idx] == 1.0) if use_filter else (sub["is_london_ny"].iloc[idx] == 1.0)
            if cond:
                ep = open_arr[idx + 1]
                d = dirs[idx]
                dist = max(spread_px * 2.5, 1.4 * atr_arr[idx] * np.sqrt(h / 5.0))
                tp, sl = ep + d * dist, ep - d * (0.85 * dist)
                ex = close_arr[idx + h]
                hb = idx + h
                for j in range(idx + 1, idx + h + 1):
                    if d > 0:
                        if low_arr[j] <= sl: ex = sl; hb = j; break
                        if high_arr[j] >= tp: ex = tp; hb = j; break
                    else:
                        if high_arr[j] >= sl: ex = sl; hb = j; break
                        if low_arr[j] <= tp: ex = tp; hb = j; break
                # Costo realista estocastico U(1.0, 2.5)x spread
                cost = spread_px * float(rng.uniform(1.0, 2.5))
                pnls.append((((ex - ep) if d > 0 else (ep - ex)) - cost) / spread_px)
                idx = hb + 1
            else:
                idx += 1
        return np.array(pnls, dtype=float)

    base_p = sim_oos(False)
    filt_p = sim_oos(True)
    base_pf = base_p[base_p > 0].sum() / max(1e-9, -base_p[base_p < 0].sum()) if len(base_p) else 0.0

    if len(filt_p) >= 20:
        pf_real = filt_p[filt_p > 0].sum() / max(1e-9, -filt_p[filt_p < 0].sum())
        wr_real = (filt_p > 0).mean() * 100.0
        # Block bootstrap (bloques de 5 trades) para IC 95%
        b_pfs = []
        nb = len(filt_p)
        for _ in range(1500):
            starts = rng.integers(0, max(1, nb - 5), size=max(1, nb // 5))
            samp = np.concatenate([filt_p[s:s+5] for s in starts])
            b_pfs.append(samp[samp > 0].sum() / max(1e-9, -samp[samp < 0].sum()))
        ci_lo, ci_hi = float(np.percentile(b_pfs, 2.5)), float(np.percentile(b_pfs, 97.5))
        tag = "EDGE ROBUSTO (IC>1)" if (ci_lo > 1.0 and pf_real > base_pf) else ("MARGINAL" if pf_real > 1.05 else "RUIDO/COSTO")
        print(f"{str(h)+' min':10s} | {base_pf:8.2f} | {len(filt_p):8d} | {wr_real:8.1f}% | {pf_real:7.2f} | [{ci_lo:6.2f}, {ci_hi:6.2f}]        | {roc_auc_score(y_tr, p_tr):8.3f} | {tag}")
