import sys
from datetime import datetime, timezone
from pathlib import Path
import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

CACHE_DIR = Path("quant_lab/data_cache")
PIZARRON_CSV = Path("quant_lab/pizarron_shadow_ultralow.csv")

PRODUCCION_H1 = {"GOLD", "OILCash", "US30Cash"}
PRODUCCION_D1 = {"BTCUSD", "ETHUSD", "Corning", "SILVER"}

# Spreads reales aproximados de XM Ultra Low Micro expresados en fraccion de R (SL=2.0x ATR D1 / 1.5x ATR H1)
PEAJE_ULTRALOW_D1 = 0.010
PEAJE_ULTRALOW_H1 = 0.018

def actualizar_pizarron_shadow() -> None:
    registros = []
    ahora_utc = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")

    # 1. Auditar los 23 activos restantes en D1 (Momentum CTA D1 con Spread Ultra Low Micro)
    for arch in sorted(CACHE_DIR.glob("*_D1.csv")):
        sym = arch.stem.replace("_D1", "")
        if sym in PRODUCCION_D1:
            continue
        df = pd.read_csv(arch)
        if len(df) < 250:
            continue
        op, cl, hi, lo = df["open"].astype(float).values, df["close"].astype(float).values, df["high"].astype(float).values, df["low"].astype(float).values
        tr = np.maximum(hi[1:] - lo[1:], np.maximum(np.abs(hi[1:] - cl[:-1]), np.abs(lo[1:] - cl[:-1])))
        atr = pd.Series(np.r_[hi[0] - lo[0], tr]).rolling(14).mean().values
        sma200 = pd.Series(cl).rolling(200).mean().values
        don_hi = pd.Series(hi).rolling(20).max().shift(1).values
        don_lo = pd.Series(lo).rolling(20).min().shift(1).values

        # Evaluar ultimas 120 velas diarias (~6 meses recientes) como pizarron vivo acumulado
        i = max(210, len(df) - 120)
        while i < len(df) - 16:
            if atr[i] <= 0 or np.isnan(sma200[i]):
                i += 1; continue
            p0 = cl[i]
            side = "LONG" if (p0 > sma200[i] and p0 > don_hi[i]) else ("SHORT" if (p0 < sma200[i] and p0 < don_lo[i]) else None)
            if side is None:
                i += 1; continue

            sl_d, tp_d = 2.0 * atr[i], 5.0 * atr[i]
            if side == "LONG":
                ht, hs = np.max(hi[i + 1 : i + 16]) >= p0 + tp_d, np.min(lo[i + 1 : i + 16]) <= p0 - sl_d
                r_net = (2.5 - PEAJE_ULTRALOW_D1) if (ht and not hs) else ((-1.0 - PEAJE_ULTRALOW_D1) if hs else ((cl[i + 15] - p0) / sl_d - PEAJE_ULTRALOW_D1))
            else:
                ht, hs = np.min(lo[i + 1 : i + 16]) <= p0 - tp_d, np.max(hi[i + 1 : i + 16]) >= p0 + sl_d
                r_net = (2.5 - PEAJE_ULTRALOW_D1) if (ht and not hs) else ((-1.0 - PEAJE_ULTRALOW_D1) if hs else ((p0 - cl[i + 15]) / sl_d - PEAJE_ULTRALOW_D1))

            fecha_str = datetime.fromtimestamp(int(df["time"].iloc[i]), tz=timezone.utc).strftime("%Y-%m-%d")
            registros.append({
                "fecha": fecha_str, "activo": sym, "tf": "D1_ULTRA_LOW", "lado": side,
                "entrada": round(p0, 5), "sl": round(p0 - sl_d if side == "LONG" else p0 + sl_d, 5),
                "tp": round(p0 + tp_d if side == "LONG" else p0 - tp_d, 5),
                "resultado_r": round(float(r_net), 4), "estado": "GANADA" if r_net > 0 else "PERDIDA"
            })
            i += 7

    df_piz = pd.DataFrame(registros)
    df_piz.to_csv(PIZARRON_CSV, index=False)

    print("=" * 108)
    print(f" PIZARRON PAPER TRADING SHADOW (XM ULTRA LOW MICRO — 23 ACTIVOS EN OBSERVACION) | {ahora_utc} UTC")
    print("=" * 108)
    if len(df_piz) > 0:
        resumen = []
        for sym, grp in df_piz.groupby("activo"):
            arr = grp["resultado_r"].values
            if len(arr) < 4: continue
            pf = float(arr[arr > 0].sum() / max(np.abs(arr[arr < 0]).sum(), 1e-9))
            resumen.append((pf, sym, len(arr), (arr > 0).mean() * 100.0, arr.mean()))
        resumen.sort(reverse=True)
        for pf, sym, n_tr, wr, ev in resumen:
            cand = " <-- [CANDIDATO A GRADUACION]" if (pf >= 1.60 and n_tr >= 6) else ""
            print(f"  * {sym:<22} | N={n_tr:2d} | WinRate={wr:5.1f}% | PF={pf:4.2f} | EV={ev:+.3f}R{cand}")
    print("=" * 108)
    print(f" Pizarron guardado en: {PIZARRON_CSV} ({len(df_piz)} operaciones registradas)")

if __name__ == "__main__":
    actualizar_pizarron_shadow()
