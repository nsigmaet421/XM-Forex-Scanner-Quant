from datetime import datetime
import numpy as np
import pandas as pd
from scipy.cluster.hierarchy import linkage, leaves_list, fcluster
from scipy.spatial.distance import squareform
import MetaTrader5 as mt5

UNIVERSO_CANDIDATO = ["GOLD#", "BTCUSD#", "ETHUSD#", "US100Cash#", "US500Cash#", "US30Cash#", "OILCash#", "USDJPY#", "EURUSD#"]

def denoise_corr_marchenko_pastur(corr: np.ndarray, t_obs: int, n_assets: int) -> np.ndarray:
    """Filtra autovalores de ruido mediante limite superior Marchenko-Pastur (MLAM Cap. 2)."""
    q = max(float(t_obs) / max(float(n_assets), 1.0), 1.01)
    lambda_max = (1.0 + 1.0 / np.sqrt(q)) ** 2
    vals, vecs = np.linalg.eigh(corr)
    noise_mask = vals <= lambda_max
    if np.any(noise_mask) and not np.all(noise_mask):
        vals[noise_mask] = float(np.mean(vals[noise_mask]))
    corr_clean = vecs @ np.diag(vals) @ vecs.T
    np.fill_diagonal(corr_clean, 1.0)
    return corr_clean

def hrp_cluster_weights(cov: pd.DataFrame, corr: pd.DataFrame) -> tuple[pd.Series, dict]:
    dist = np.sqrt(np.clip(0.5 * (1.0 - corr.values), 0.0, 1.0))
    np.fill_diagonal(dist, 0.0)
    link = linkage(squareform(dist), method="single")
    sort_ix = corr.index[leaves_list(link)].tolist()
    cov_sorted = cov.loc[sort_ix, sort_ix]

    # Detectar clusters de riesgo (distancia < 0.55 => correlacion > ~0.40)
    etiquetas = fcluster(link, t=0.55, criterion="distance")
    mapa_clusters = {sym: int(cid) for sym, cid in zip(corr.index, etiquetas)}

    w = pd.Series(1.0, index=sort_ix)
    clusters = [sort_ix]
    while clusters:
        clusters = [c[j:k] for c in clusters for j, k in ((0, len(c) // 2), (len(c) // 2, len(c))) if len(c) > 1]
        for i in range(0, len(clusters), 2):
            c0, c1 = clusters[i], clusters[i + 1]
            ivp0 = 1.0 / np.diag(cov_sorted.loc[c0, c0].values)
            w0 = ivp0 / ivp0.sum()
            v0 = float(w0 @ cov_sorted.loc[c0, c0].values @ w0)

            ivp1 = 1.0 / np.diag(cov_sorted.loc[c1, c1].values)
            w1 = ivp1 / ivp1.sum()
            v1 = float(w1 @ cov_sorted.loc[c1, c1].values @ w1)

            alpha = 1.0 - v0 / max(v0 + v1, 1e-16)
            w[c0] *= alpha
            w[c1] *= (1.0 - alpha)
    return w.sort_values(ascending=False), mapa_clusters

def metrologia_hrp() -> bool:
    rng = np.random.default_rng(2026)
    z1, z2, z3 = rng.normal(0, 0.01, 2000), rng.normal(0, 0.01, 2000), rng.normal(0, 0.02, 2000)
    df_s = pd.DataFrame({"A": z1, "B": 0.9 * z1 + 0.436 * z2, "C": z3})
    w, _ = hrp_cluster_weights(df_s.cov(), df_s.corr())
    return bool(w["C"] < w["A"] and abs(w.sum() - 1.0) < 1e-6)

def main() -> None:
    if not metrologia_hrp():
        print("[FALLO METROLOGIA RAM] HRP no supero la calibracion.")
        return

    if not mt5.initialize():
        print("[ERROR] Abre MetaTrader 5 antes de ejecutar hrp_portafolio.")
        return

    rets, descartados = {}, []
    for s in UNIVERSO_CANDIDATO:
        if not mt5.symbol_info(s):
            continue
        mt5.symbol_select(s, True)
        tk = mt5.symbol_info_tick(s)
        r = mt5.copy_rates_from_pos(s, mt5.TIMEFRAME_H1, 0, 500)
        if not tk or r is None or len(r) < 200:
            continue
        df = pd.DataFrame(r[:-1]).set_index("time")
        atr = float((df["high"] - df["low"]).tail(24).mean())
        peaje = ((tk.ask - tk.bid) / max(atr, 1e-9)) * 100.0
        # Filtro Six Sigma: descartar activos con friccion > 7.0% ATR
        if peaje > 7.0:
            descartados.append(f"{s} (Peaje={peaje:.1f}%)")
            continue
        rets[s] = np.log(df["close"] / df["close"].shift(1)).dropna()

    mt5.shutdown()
    df_rets = pd.DataFrame(rets).dropna()
    w_opt, clusters = hrp_cluster_weights(df_rets.cov() * 24, df_rets.corr())

    print("=" * 98)
    print(f" QUANT LAB — HIERARCHICAL RISK PARITY (HRP + FILTRO SIX SIGMA) | {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f" Metrologia RAM: PASS | Muestra: {len(df_rets)}h | Excluidos por Spread (>7%): {', '.join(descartados)}")
    print("=" * 98)
    print(f" {'ACTIVO APTO':<12} | {'CLUSTER RIESGO':<14} | {'VOL DIARIA':<10} | {'PESO HRP':<10} | {'RIESGO SUGERIDO (Base 2%)'}")
    print("-" * 98)
    for sym, peso in w_opt.items():
        vol_d = np.sqrt(df_rets[sym].var() * 24) * 100
        rk_pct = peso * 2.0
        print(f" {sym:<12} | Cluster #{clusters[sym]:<5} | {vol_d:6.2f}%    | {peso*100:6.1f}%    | {rk_pct:5.2f}% de cuenta")
    print("=" * 98)
    print(" [REGLA DE CLUSTER]: Nunca abrir 2 posiciones simultaneas dentro del mismo Cluster de Riesgo.")

if __name__ == "__main__":
    main()
