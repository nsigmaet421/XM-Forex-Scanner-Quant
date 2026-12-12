"""
MOTOR BASE INMUTABLE v2: DISTRIBUCIONES COMPLETAS DE PROBABILIDAD Y RIESGO
Experimento Tiro Unico ($3,000.00 MXN -> $3,500.00 MXN y retiro definitivo | N = 10,000 Monte Carlo)
"""
import sys
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from xm_forex import history

CAPITAL_INICIAL = 3000.00
META_FINAL = 3500.00
ESCALONES_BASE = [(2.0, 250.00), (1.5, 150.00), (1.0, 100.00)]

SPECS_PARES = {
    "EUR/USD": {"pip": 0.0001, "spread_pips": 1.0, "pip_val_1micro": 1.85},
    "USD/JPY": {"pip": 0.01,   "spread_pips": 1.1, "pip_val_1micro": 1.00},
}

def cargar_par(pair: str) -> pd.DataFrame:
    df = history.load_history(pair, "4h").sort_values("datetime").reset_index(drop=True)
    df["dt"] = pd.to_datetime(df["datetime"], utc=True)
    return df

def _ic95_binom(k: int, n: int) -> tuple:
    p = k / max(1, n)
    se = np.sqrt(max(0.0, p * (1.0 - p) / max(1, n)))
    return (max(0.0, (p - 1.96 * se) * 100.0), min(100.0, (p + 1.96 * se) * 100.0))

def evaluar_estrategia_tiro_unico(df: pd.DataFrame, pair: str, sig_arr: np.ndarray, nombre: str, n_runs: int = 10000, seed: int = 42) -> dict:
    spec = SPECS_PARES[pair]
    pip = spec["pip"]
    sp_pips = spec["spread_pips"]
    pv_1micro = spec["pip_val_1micro"]

    op = df["open"].to_numpy(float)
    hi = df["high"].to_numpy(float)
    lo = df["low"].to_numpy(float)
    n = len(df)

    rng = np.random.default_rng(seed)
    max_start = max(120, n - 1000)
    starts = rng.integers(110, max_start, size=n_runs)

    exitos = 0
    liquidaciones = 0
    atrapados = 0
    fallos_escalon = {1: 0, 2: 0, 3: 0}

    saldos_finales = np.empty(n_runs, dtype=float)
    dolor_flotante = np.empty(n_runs, dtype=float)
    dias_todos = np.empty(n_runs, dtype=float)
    dias_exito = []

    for k, st in enumerate(starts):
        idx = int(st)
        saldo = CAPITAL_INICIAL
        paso = 0
        velas = 0
        peor_dd = 0.0
        estado = "RUN"

        while paso < 3 and idx < n - 5:
            s = int(sig_arr[idx])
            if s == 0:
                idx += 1
                continue

            direccion = (1 if rng.random() < 0.5 else -1) if s == 99 else s
            lote, meta_mxn = ESCALONES_BASE[paso]
            ep = op[idx + 1]
            v_pip = pv_1micro * lote
            stop_out_xm = 40.0 * lote

            for j in range(idx + 1, n):
                fav_mxn = (((hi[j] - ep) if direccion == 1 else (ep - lo[j])) / pip - sp_pips) * v_pip
                adv_mxn = (((ep - lo[j]) if direccion == 1 else (hi[j] - ep)) / pip + sp_pips) * v_pip

                dd_inst = (CAPITAL_INICIAL - saldo) + adv_mxn
                if dd_inst > peor_dd:
                    peor_dd = dd_inst

                if (saldo - adv_mxn) <= stop_out_xm:
                    saldo = stop_out_xm
                    estado = "LIQ"
                    fallos_escalon[paso + 1] += 1
                    velas += (j - idx)
                    idx = j + 1
                    break

                if fav_mxn >= meta_mxn:
                    saldo += meta_mxn
                    paso += 1
                    velas += (j - idx)
                    idx = j + 1
                    if saldo >= META_FINAL - 0.01:
                        estado = "OK"
                    break
            else:
                estado = "TRAP"
                break

            if estado in ("LIQ", "OK"):
                break

        d_tot = velas * 4.0 / 24.0
        if estado == "OK":
            exitos += 1
            dias_exito.append(d_tot)
        elif estado == "LIQ":
            liquidaciones += 1
        else:
            atrapados += 1

        saldos_finales[k] = saldo
        dolor_flotante[k] = peor_dd
        dias_todos[k] = d_tot

    pnl_arr = saldos_finales - CAPITAL_INICIAL
    d_ok_arr = np.array(dias_exito, dtype=float) if dias_exito else np.array([0.0])

    return {
        "nombre": nombre,
        "pair": pair,
        "n_runs": n_runs,
        "exito_pct": exitos / n_runs * 100.0,
        "exito_ic95": _ic95_binom(exitos, n_runs),
        "liq_pct": liquidaciones / n_runs * 100.0,
        "liq_ic95": _ic95_binom(liquidaciones, n_runs),
        "trap_pct": atrapados / n_runs * 100.0,
        "fallos_escalon": fallos_escalon,
        "pnl_mean": float(np.mean(pnl_arr)),
        "pnl_std": float(np.std(pnl_arr)),
        "pnl_pcts": {p: float(np.percentile(pnl_arr, p)) for p in (5, 10, 25, 50, 75, 95)},
        "dd_mean": float(np.mean(dolor_flotante)),
        "dd_std": float(np.std(dolor_flotante)),
        "dd_pcts": {p: float(np.percentile(dolor_flotante, p)) for p in (50, 75, 90, 95)},
        "dias_mean": float(np.mean(d_ok_arr)),
        "dias_std": float(np.std(d_ok_arr)),
        "dias_pcts": {p: float(np.percentile(d_ok_arr, p)) for p in (25, 50, 75, 95)},
    }

def imprimir_distribucion_completa(r: dict, base_r: dict = None):
    cada_x = (100.0 / r["liq_pct"]) if r["liq_pct"] > 0 else 999.0
    delta_str = ""
    if base_r is not None:
        d_ok = r["exito_pct"] - base_r["exito_pct"]
        d_liq = r["liq_pct"] - base_r["liq_pct"]
        d_ev = r["pnl_mean"] - base_r["pnl_mean"]
        delta_str = f"  [vs Base -> Exito: {d_ok:+5.1f}% | Liq: {d_liq:+5.1f}% | EV: ${d_ev:+6.2f}]"

    print(f"\n  * {r['nombre']}{delta_str}")
    print(f"    1. PROBABILIDADES (N={r['n_runs']}):")
    print(f"       - Exito (+$500 MXN) : {r['exito_pct']:5.1f}% (IC95: [{r['exito_ic95'][0]:4.1f}%, {r['exito_ic95'][1]:4.1f}%])")
    print(f"       - Liquidacion Total : {r['liq_pct']:5.1f}% (IC95: [{r['liq_ic95'][0]:4.1f}%, {r['liq_ic95'][1]:4.1f}%]) -> 1 cada {cada_x:4.1f} intentos | Fallos E1:{r['fallos_escalon'][1]} / E2:{r['fallos_escalon'][2]} / E3:{r['fallos_escalon'][3]}")
    print(f"       - Atrapado fin datos: {r['trap_pct']:5.1f}%")
    p = r["pnl_pcts"]
    print(f"    2. DISTRIBUCION DE DINERO NETO (MXN): Promedio ${r['pnl_mean']:+7.2f} | Desv.Est ${r['pnl_std']:7.2f}")
    print(f"       - Percentiles PnL   : P5=${p[5]:+8.2f} | P10=${p[10]:+8.2f} | P25=${p[25]:+7.2f} | P50=${p[50]:+7.2f} | P95=${p[95]:+7.2f}")
    d = r["dd_pcts"]
    print(f"    3. DISTRIBUCION DE DOLOR FLOTANTE (MAE MXN): Promedio -${r['dd_mean']:7.2f} | Desv.Est ${r['dd_std']:7.2f}")
    print(f"       - Percentiles Dolor : P50=-${d[50]:7.2f} | P75=-${d[75]:7.2f} | P90=-${d[90]:7.2f} | P95=-${d[95]:7.2f}")
    t = r["dias_pcts"]
    print(f"    4. DISTRIBUCION DE TIEMPO EN EXITO (DIAS): Promedio {r['dias_mean']:5.1f}d | Desv.Est {r['dias_std']:5.1f}d")
    print(f"       - Percentiles Dias  : P25={t[25]:4.1f}d | P50={t[50]:4.1f}d | P75={t[75]:4.1f}d | P95={t[95]:5.1f}d")

if __name__ == "__main__":
    print("=" * 114)
    print(" LINEA BASE INMUTABLE v2: DISTRIBUCIONES COMPLETAS DE PROBABILIDAD ($3,000 -> $3,500 MXN | N = 10,000)")
    print("=" * 114)
    for pair in ("EUR/USD", "USD/JPY"):
        df = cargar_par(pair)
        dow = df["dt"].dt.dayofweek.to_numpy(int)
        hr = df["dt"].dt.hour.to_numpy(int)
        cl = df["close"].astype(float)
        z = ((cl - cl.rolling(20).mean().bfill()) / cl.rolling(20).std().bfill().replace(0, 1e-6)).to_numpy(float)

        sig_blind = np.where((dow == 4) & (hr >= 16), 0, 99)
        sig_blind[:105] = 0
        res_blind = evaluar_estrategia_tiro_unico(df, pair, sig_blind, "0. LINEA BASE: Blind Walk (Azar a ciegas)")

        sig_z = np.zeros(len(df), dtype=int)
        for i in range(105, len(df) - 2):
            if not (dow[i] == 4 and hr[i] >= 16) and abs(z[i]) >= 1.5:
                sig_z[i] = -1 if z[i] > 0 else 1
        res_z = evaluar_estrategia_tiro_unico(df, pair, sig_z, "1. Estrategia Base: Reversion Z > 1.5")

        print(f"\n>>> ACTIVO: {pair} ({len(df)} velas 4H | Capital: $3,000.00 MXN -> Meta: $3,500.00 MXN)")
        imprimir_distribucion_completa(res_blind)
        imprimir_distribucion_completa(res_z, base_r=res_blind)
