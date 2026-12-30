import time
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parent.parent

def evaluar_probabilidad_m15(
    cierres_m15: np.ndarray,
    direccion: str = "BUY",
    sl_distancia: float = 0.25,
    horizontes_velas: tuple[int, ...] = (32, 96),
    n_sim_mc: int = 10_000,
    seed: int = 42,
) -> dict:
    """
    Calculador operativo M15 (Modulo B EWMA + Cuantiles Empiricos + First-Passage Monte Carlo).
    - cierres_m15: array cronologico de precios de cierre M15 (minimo 500 velas).
    - direccion: 'BUY' o 'SELL'.
    - sl_distancia: distancia absoluta al Stop Loss (1R) en unidades de precio (ej. 0.25 en USDJPY).
    """
    t0 = time.perf_counter()
    precios = np.asarray(cierres_m15, dtype=float)
    precios = precios[precios > 0]
    if len(precios) < 300:
        raise ValueError("Se requieren al menos 300 velas M15 para calibrar cuantiles empiricos.")

    P0 = float(precios[-1])
    r = np.log(precios[1:] / precios[:-1])

    # Volatilidad EWMA causal (span=60 velas M15 = 15 horas)
    sig_ewma_serie = pd.Series(r).ewm(span=60, adjust=False).std(bias=False).values
    sig_actual = float(sig_ewma_serie[-1])

    # Deteccion de ruptura de regimen reciente (ultimas 16 velas = 4 horas)
    ret_4h = float(np.log(precios[-1] / precios[-17]))
    z_regimen_4h = ret_4h / max(sig_actual * np.sqrt(16.0), 1e-12)
    ruptura_activa = abs(z_regimen_4h) > 1.96

    # Conos proyectados (M2 EWMA + M3 Cuantiles Empiricos)
    conos = {}
    for H in horizontes_velas:
        vol_H = sig_actual * np.sqrt(H)
        drift_H = -0.5 * (sig_actual ** 2) * H

        # Cuantiles empiricos estandarizados sobre historial
        acc_r = pd.Series(r).rolling(H).sum().values
        sig_base = np.roll(sig_ewma_serie, H)
        valid = (~np.isnan(acc_r)) & (np.arange(len(acc_r)) >= H)
        z_emp = acc_r[valid] / np.maximum(sig_base[valid] * np.sqrt(H), 1e-12)

        q68 = np.nanquantile(z_emp, [0.16, 0.84])
        q95 = np.nanquantile(z_emp, [0.025, 0.975])
        q99 = np.nanquantile(z_emp, [0.005, 0.995])

        conos[f"H_{H}_velas"] = {
            "horas": round(H * 0.25, 1),
            "mediana": round(float(P0 * np.exp(drift_H)), 3),
            "banda_68_empirica": [round(float(P0 * np.exp(q68[0] * vol_H)), 3), round(float(P0 * np.exp(q68[1] * vol_H)), 3)],
            "banda_95_ewma":     [round(float(P0 * np.exp(drift_H - 1.96 * vol_H)), 3), round(float(P0 * np.exp(drift_H + 1.96 * vol_H)), 3)],
            "banda_95_empirica": [round(float(P0 * np.exp(q95[0] * vol_H)), 3), round(float(P0 * np.exp(q95[1] * vol_H)), 3)],
            "banda_99_empirica": [round(float(P0 * np.exp(q99[0] * vol_H)), 3), round(float(P0 * np.exp(q99[1] * vol_H)), 3)],
        }

    # Probabilidad First-Passage: tocar +1.35R / +2.75R / +4.00R antes de -1R (Bootstrap Empirico Escalado por EWMA)
    # Normalizamos innovaciones historicas para conservar curtosis real (51.18) y re-escalamos a sig_actual
    z_innov = r[60:] / np.maximum(sig_ewma_serie[60:], 1e-12)
    rng = np.random.default_rng(seed)
    H_max = max(horizontes_velas)
    shocks = rng.choice(z_innov, size=(n_sim_mc, H_max), replace=True) * sig_actual
    trayectorias = P0 * np.exp(np.cumsum(shocks, axis=1))

    signo = 1.0 if direccion.upper() == "BUY" else -1.0
    nivel_sl = P0 - signo * sl_distancia
    objetivos_R = {"PYR1_1.35R": 1.35, "PYR2_2.75R": 2.75, "PYR3_4.00R": 4.00}

    prob_objetivos = {}
    for nombre_tp, mult_r in objetivos_R.items():
        nivel_tp = P0 + signo * (mult_r * sl_distancia)
        if signo > 0:
            toco_tp = trayectorias >= nivel_tp
            toco_sl = trayectorias <= nivel_sl
        else:
            toco_tp = trayectorias <= nivel_tp
            toco_sl = trayectorias >= nivel_sl

        # Primer paso en que toca TP vs primer paso en que toca SL
        idx_tp = np.where(toco_tp.any(axis=1), toco_tp.argmax(axis=1), H_max + 1)
        idx_sl = np.where(toco_sl.any(axis=1), toco_sl.argmax(axis=1), H_max + 1)

        gana_antes_sl = int(np.sum((idx_tp <= H_max) & (idx_tp < idx_sl)))
        pierde_antes_tp = int(np.sum((idx_sl <= H_max) & (idx_sl <= idx_tp)))
        abierta_sin_tocar = int(n_sim_mc - gana_antes_sl - pierde_antes_tp)

        prob_objetivos[nombre_tp] = {
            "precio_tp": round(nivel_tp, 3),
            "prob_tocar_tp_antes_sl_pct": round(gana_antes_sl / n_sim_mc * 100.0, 2),
            "prob_tocar_sl_antes_tp_pct": round(pierde_antes_tp / n_sim_mc * 100.0, 2),
            "prob_en_rango_sin_tocar_pct": round(abierta_sin_tocar / n_sim_mc * 100.0, 2),
        }

    dt_ms = (time.perf_counter() - t0) * 1000.0
    return {
        "P0": round(P0, 3),
        "direccion": direccion.upper(),
        "sl_precio": round(nivel_sl, 3),
        "sl_distancia_1R": sl_distancia,
        "sigma_ewma_m15_pct": round(sig_actual * 100.0, 4),
        "z_regimen_4h": round(z_regimen_4h, 3),
        "ruptura_regimen_activa": ruptura_activa,
        "conos_proyectados": cones if False else conos,
        "probabilidades_tp_antes_sl": prob_objetivos,
        "tiempo_calculo_ms": round(dt_ms, 2),
    }

if __name__ == "__main__":
    # Probar sobre las velas reales M15 de USDJPY
    dfs = []
    for p in ROOT.rglob("*.csv"):
        if any(x in p.parts for x in (".git", "__pycache__", "archive_legacy", "backups", "estudio_probabilidad_grafica")):
            continue
        if "USDJPY" not in p.name.upper():
            continue
        try:
            df = pd.read_csv(p)
        except Exception:
            continue
        cols_low = {c.lower(): c for c in df.columns}
        col_t = next((cols_low[k] for k in ("time", "date", "datetime", "timestamp") if k in cols_low), None)
        col_p = next((cols_low[k] for k in ("close", "price", "x", "bid") if k in cols_low), None)
        if col_t and col_p:
            sub = df[[col_t, col_p]].rename(columns={col_t: "date", col_p: "price"}).dropna()
            sub["price"] = pd.to_numeric(sub["price"], errors="coerce")
            sub = sub[sub["price"] > 0].dropna()
            u = "ms" if sub["date"].iloc[0] > 1e11 else "s"
            sub["date"] = pd.to_datetime(sub["date"], unit=u)
            dfs.append(sub)

    df_m1 = pd.concat(dfs, ignore_index=True).sort_values("date").drop_duplicates("date")
    df_m15 = df_m1.set_index("date")["price"].resample("15min").last().dropna()

    # Simular consulta en vivo al cierre de la serie con SL = 0.25 JPY (25 pips)
    res = evaluar_probabilidad_m15(df_m15.values[-5000:], direccion="BUY", sl_distancia=0.25)

    print("=" * 92)
    print(f" CALCULADOR PROBABILIDAD M15 EN VIVO | P0={res['P0']} | Dir={res['direccion']} | SL={res['sl_precio']} | {res['tiempo_calculo_ms']} ms")
    print("=" * 92)
    print(f" Volatilidad EWMA M15: {res['sigma_ewma_m15_pct']}% | z* Regimen 4h: {res['z_regimen_4h']} | Ruptura Activa: {res['ruptura_regimen_activa']}")
    print("\n [1] CONOS DE PROBABILIDAD PROYECTADOS:")
    for k, v in res["conos_proyectados"].items():
        print(f"   - {k} ({v['horas']}h): Mediana={v['mediana']} | 68%={v['banda_68_empirica']} | 95%_Emp={v['banda_95_empirica']} | 99%_Emp={v['banda_99_empirica']}")
    print("\n [2] PROBABILIDAD FIRST-PASSAGE (TOCAR TP ANTES DE SL EN 24 HORAS):")
    for tp_nom, info in res["probabilidades_tp_antes_sl"].items():
        print(f"   - {tp_nom:10s} (TP={info['precio_tp']}): P(TP antes SL) = {info['prob_tocar_tp_antes_sl_pct']:5.2f}% | "
              f"P(SL antes TP) = {info['prob_tocar_sl_antes_tp_pct']:5.2f}% | Sin tocar = {info['prob_en_rango_sin_tocar_pct']:5.2f}%")
    print("=" * 92)
