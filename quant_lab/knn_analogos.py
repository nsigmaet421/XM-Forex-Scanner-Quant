import sys
import numpy as np
import pandas as pd

def buscar_analogos_knn(sym_clean: str, k: int = 30, horiz_h: int = 6) -> dict:
    df = pd.read_csv(f"quant_lab/data_cache/{sym_clean}_H1.csv")
    df["dt"] = pd.to_datetime(df["time"], unit="s", utc=True)
    hr = df["dt"].dt.hour.values

    cl = df["close"].astype(float)
    tr = np.maximum(df["high"] - df["low"], np.maximum((df["high"] - cl.shift(1)).abs(), (df["low"] - cl.shift(1)).abs()))
    atr = tr.rolling(14).mean()

    f_z50 = (cl - cl.ewm(span=50).mean()) / np.maximum(atr, 1e-9)
    f_rvol = df["tick_volume"] / np.maximum(df["tick_volume"].rolling(24).mean(), 1.0)
    f_mom4 = (cl - cl.shift(4)) / np.maximum(atr, 1e-9)
    f_sin = np.sin(2 * np.pi * hr / 24.0)
    f_cos = np.cos(2 * np.pi * hr / 24.0)

    feat = pd.DataFrame({"z50": f_z50, "rvol": f_rvol, "mom4": f_mom4, "sin": f_sin, "cos": f_cos}).dropna()
    valid_idx = feat.index.values
    mu, sd = feat.mean(), feat.std().replace(0, 1.0)
    norm = (feat - mu) / sd

    actual = norm.iloc[-1].values
    hist_norm = norm.iloc[:-24].values
    hist_idx = valid_idx[:-24]
    hist_idx = hist_idx[hist_idx + horiz_h < len(df)]
    hist_norm = hist_norm[:len(hist_idx)]

    dists = np.linalg.norm(hist_norm - actual, axis=1)
    top_k = np.argsort(dists)[:k]

    mfe_up, mfe_dn, rets_atr = [], [], []
    for pos in top_k:
        idx0 = int(hist_idx[pos])
        p0 = float(cl.iloc[idx0])
        a0 = max(float(atr.iloc[idx0]), 1e-9)
        fut_hi = float(df["high"].iloc[idx0 + 1 : idx0 + horiz_h + 1].max())
        fut_lo = float(df["low"].iloc[idx0 + 1 : idx0 + horiz_h + 1].min())
        fut_cl = float(cl.iloc[idx0 + horiz_h])
        mfe_up.append((fut_hi - p0) / a0)
        mfe_dn.append((p0 - fut_lo) / a0)
        rets_atr.append((fut_cl - p0) / a0)

    rets_arr = np.array(rets_atr)
    return {
        "analogos_k": k,
        "horizonte_h": horiz_h,
        "prob_subida_pct": round(float((rets_arr > 0).mean() * 100.0), 1),
        "retorno_mediano_atr": round(float(np.median(rets_arr)), 2),
        "mfe_alcista_mediano_atr": round(float(np.median(mfe_up)), 2),
        "mae_bajista_mediano_atr": round(float(np.median(mfe_dn)), 2),
        "ratio_asimetria_long": round(float(np.median(mfe_up) / max(np.median(mfe_dn), 1e-6)), 2),
    }

def main() -> None:
    activos = [sys.argv[1].replace("#", "")] if len(sys.argv) >= 2 else ["GOLD", "BTCUSD", "US100Cash", "US500Cash", "OILCash"]
    print("=" * 104)
    print(" QUANT LAB — KNN MARKET REPLAY MULTIDIMENSIONAL (30 GEMELOS HISTORICOS IDENTICOS)")
    print("=" * 104)
    for s in activos:
        r = buscar_analogos_knn(s, k=30, horiz_h=6)
        print(f"  * {s:<10} | Prob. Alcista 6h: {r['prob_subida_pct']:5.1f}% | Ret. Mediano: {r['retorno_mediano_atr']:+.2f} ATR | MFE Up: +{r['mfe_alcista_mediano_atr']:.2f} vs MAE Dn: -{r['mae_bajista_mediano_atr']:.2f} (Ratio {r['ratio_asimetria_long']:.2f}x)")
    print("=" * 104)

if __name__ == "__main__":
    main()