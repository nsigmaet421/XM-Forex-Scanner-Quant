from pathlib import Path

ROOT = Path(__file__).resolve().parent

medidor_code = '''#!/usr/bin/env python3
"""
MEDIDOR EMPIRICO DE MAE/MFE, TERMOMETRO ALINEADO POR HORA UTC Y RIESGO DE STOP/LIQUIDACION (v2.0)
100% aislado de v15.1. Exporta termometro_snapshot() para escaner_muy_corto.py.
"""
import MetaTrader5 as mt5
import numpy as np
import pandas as pd
from xm_forex import history, data

def intraday_tod_rank(df_m1, current_range_pips, current_utc_hour, pip):
    """Compara el rango de hoy contra el rango acumulado hasta la misma hora UTC en dias historicos."""
    if df_m1 is None or df_m1.empty:
        return 50.0, 0.0
    m1_by_day = df_m1.groupby(df_m1["dt"].dt.date)
    hist_ranges = []
    for _, g in m1_by_day:
        sub = g[g["dt"].dt.hour <= int(current_utc_hour)]
        if len(sub) > 5:
            hist_ranges.append(float((sub["high"].max() - sub["low"].min()) / pip))
    if len(hist_ranges) < 5:
        return 50.0, current_range_pips
    arr = np.array(hist_ranges, dtype=float)
    return float((arr < current_range_pips).mean() * 100.0), float(np.median(arr))

def calc_directional_mae_mfe(df_m1, horizons=(1, 10, 60, 120), pip=0.01):
    """Calcula excursiones adversas (MAE) y favorables (MFE) direccionales empiricas en pips."""
    op = df_m1["open"].to_numpy(float)
    hi = df_m1["high"].to_numpy(float)
    lo = df_m1["low"].to_numpy(float)
    cl = df_m1["close"].to_numpy(float)
    # Direccion causal por impulso previo de 5 velas
    mom5 = pd.Series(cl).diff(5).fillna(0.0).to_numpy(float)
    dirs = np.where(mom5 >= 0, 1.0, -1.0)

    res = {}
    for h in horizons:
        n = len(op) - h - 1
        if n < 100:
            continue
        mae = np.zeros(n, dtype=float)
        mfe = np.zeros(n, dtype=float)
        for i in range(n):
            ep = op[i + 1]
            w_hi = hi[i + 1:i + 1 + h].max()
            w_lo = lo[i + 1:i + 1 + h].min()
            if dirs[i] > 0:
                mae[i] = max(0.0, (ep - w_lo) / pip)
                mfe[i] = max(0.0, (w_hi - ep) / pip)
            else:
                mae[i] = max(0.0, (w_hi - ep) / pip)
                mfe[i] = max(0.0, (ep - w_lo) / pip)

        p75_mae = float(np.percentile(mae, 75))
        p75_mfe = float(np.percentile(mfe, 75))
        res[h] = {
            "mae_p50": float(np.percentile(mae, 50)),
            "mae_p75": p75_mae,
            "mae_p90": float(np.percentile(mae, 90)),
            "mae_p99": float(np.percentile(mae, 99)),
            "mfe_p50": float(np.percentile(mfe, 50)),
            "mfe_p75": p75_mfe,
            "mfe_p90": float(np.percentile(mfe, 90)),
            "emp_payoff_p75": float(p75_mfe / max(0.1, p75_mae)),
            "p_stop_10": float((mae >= 10.0).mean() * 100.0),
            "p_stop_20": float((mae >= 20.0).mean() * 100.0),
            "p_stop_30": float((mae >= 30.0).mean() * 100.0),
            "p_stop_50": float((mae >= 50.0).mean() * 100.0),
        }
    return res

def termometro_snapshot(sym_mt5="USDJPY#", df_m1=None):
    """Snapshot reutilizable para escaner_muy_corto.py."""
    own_mt5 = False
    if df_m1 is None:
        if not mt5.initialize():
            return None
        own_mt5 = True
        mt5.symbol_select(sym_mt5, True)
        rates = mt5.copy_rates_from_pos(sym_mt5, mt5.TIMEFRAME_M1, 0, 60000)
        if rates is None or len(rates) < 1000:
            if own_mt5: mt5.shutdown()
            return None
        df_m1 = pd.DataFrame(rates)
        df_m1["dt"] = pd.to_datetime(df_m1["time"], unit="s", utc=True)
    elif "dt" not in df_m1.columns:
        df_m1 = df_m1.copy()
        df_m1["dt"] = pd.to_datetime(df_m1["datetime"], utc=True)

    if own_mt5:
        mt5.shutdown()

    pip = 0.01 if "JPY" in sym_mt5 else (0.1 if any(k in sym_mt5 for k in ("GOLD", "US500", "ETH", "SOL")) else 0.0001)
    last_dt = df_m1["dt"].iloc[-1]
    hoy_df = df_m1[df_m1["dt"].dt.date == last_dt.date()]
    today_range = float((hoy_df["high"].max() - hoy_df["low"].min()) / pip) if len(hoy_df) else 0.0
    pct_tod, med_tod = intraday_tod_rank(df_m1, today_range, last_dt.hour, pip)

    regime = "EXPLOSIVO" if pct_tod >= 85 else ("MOVIDO" if pct_tod >= 60 else ("NORMAL" if pct_tod >= 30 else "CALMA"))
    mae_mfe = calc_directional_mae_mfe(df_m1.tail(30000), horizons=(1, 10, 60, 120), pip=pip)
    return {
        "symbol": sym_mt5,
        "regime": regime,
        "today_range_pips": today_range,
        "median_tod_pips": med_tod,
        "pct_rank_tod": pct_tod,
        "mae_mfe": mae_mfe,
    }

def main():
    print("=" * 92)
    print(" MEDIDOR EMPIRICO v2.0: MAE/MFE DIRECCIONAL, ALINEACION UTC Y PROBABILIDAD STOP/LIQ")
    print("=" * 92)
    usdmxn, _ = data.usd_mxn()

    for sym in ["USDJPY#", "EURUSD#", "GOLD#"]:
        snap = termometro_snapshot(sym)
        if snap is None:
            continue
        print(f"\n>>> ACTIVO: {sym:10s} | Rango HOY: {snap['today_range_pips']:.1f} pips vs Mediana a esta hora UTC: {snap['median_tod_pips']:.1f} pips")
        print(f"    Percentil Alineado UTC: {snap['pct_rank_tod']:.1f}% -> REGIMEN HOY: {snap['regime']}")
        print(f"\n    {'Horizonte':10s} | {'MAE P50/P75/P90':18s} | {'MFE P50/P75/P90':18s} | {'Payoff P75':10s} | {'P(SL>=10)':9s} | {'P(SL>=20)':9s} | {'P(SL>=30)':9s}")
        print("    " + "-" * 96)
        for h, m in snap["mae_mfe"].items():
            mae_s = f"{m['mae_p50']:.1f}/{m['mae_p75']:.1f}/{m['mae_p90']:.1f}"
            mfe_s = f"{m['mfe_p50']:.1f}/{m['mfe_p75']:.1f}/{m['mfe_p90']:.1f}"
            print(f"    {str(h)+' min':10s} | {mae_s:18s} | {mfe_s:18s} | {m['emp_payoff_p75']:8.2f}x | {m['p_stop_10']:7.1f}%  | {m['p_stop_20']:7.1f}%  | {m['p_stop_30']:7.1f}%")

if __name__ == "__main__":
    main()
'''
(ROOT / "medidor_volatilidad_liquidacion.py").write_text(medidor_code, encoding="utf-8")
print("[MEDIDOR v2.0 OK] MAE/MFE direccional, alineacion por hora UTC y termometro_snapshot() listos.")
