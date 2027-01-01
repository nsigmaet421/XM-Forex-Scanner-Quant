import sys
from datetime import datetime, timezone
from pathlib import Path
import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

CACHE_DIR = Path("quant_lab/data_cache")
PIZARRON_CSV = Path("quant_lab/pizarron_shadow_ultralow.csv")

# Solo los 6 candidatos con ventaja secular + bajo spread real en XM Ultra Low Micro
CANDIDATOS_ULTRALOW = {
    "EURUSD":    (0.0001, 0.7),
    "AUDUSD":    (0.0001, 0.8),
    "US500Cash": (0.01,   0.6),
    "US100Cash": (0.01,   1.2),
    "GER40Cash": (0.01,   1.2),
    "JP225Cash": (0.01,   4.0),
}

def actualizar_pizarron_shadow() -> None:
    registros = []
    ahora_utc = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")

    for sym, (pt, spr_pips) in CANDIDATOS_ULTRALOW.items():
        arch = CACHE_DIR / f"{sym}_D1.csv"
        if not arch.exists():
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

        # Evaluar ultimas 180 velas diarias (~9 meses recientes) como pizarron vivo acumulado
        i = max(210, len(df) - 180)
        while i < len(df) - 16:
            if atr[i] <= 0 or np.isnan(sma200[i]):
                i += 1; continue
            p0 = cl[i]
            side = "LONG" if (p0 > sma200[i] and p0 > don_hi[i]) else ("SHORT" if (p0 < sma200[i] and p0 < don_lo[i]) else None)
            if side is None:
                i += 1; continue

            sl_d, tp_d = 2.0 * atr[i], 5.0 * atr[i]
            peaje_r = ((spr_pips + 0.25) * pt) / sl_d
            if side == "LONG":
                ht, hs = np.max(hi[i + 1 : i + 16]) >= p0 + tp_d, np.min(lo[i + 1 : i + 16]) <= p0 - sl_d
                r_net = (2.5 - peaje_r) if (ht and not hs) else ((-1.0 - peaje_r) if hs else ((cl[i + 15] - p0) / sl_d - peaje_r))
            else:
                ht, hs = np.min(lo[i + 1 : i + 16]) <= p0 - tp_d, np.max(hi[i + 1 : i + 16]) >= p0 + sl_d
                r_net = (2.5 - peaje_r) if (ht and not hs) else ((-1.0 - peaje_r) if hs else ((p0 - cl[i + 15]) / sl_d - peaje_r))

            fecha_str = pd.Timestamp(int(df["time"].iloc[i]), unit="s", tz="UTC").strftime("%Y-%m-%d")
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
    print(f" PIZARRON SHADOW ENFOCADO (6 CANDIDATOS XM ULTRA LOW MICRO) | {ahora_utc} UTC")
    print("=" * 108)
    if len(df_piz) > 0:
        for sym, grp in df_piz.groupby("activo"):
            arr = grp["resultado_r"].values
            pf = float(arr[arr > 0].sum() / max(np.abs(arr[arr < 0]).sum(), 1e-9))
            cand = " <-- [APTO PARA GRADUAR]" if (pf >= 1.50 and len(arr) >= 6) else ""
            print(f"  * {sym:<12} | N={len(arr):2d} | WinRate={(arr>0).mean()*100:5.1f}% | PF={pf:4.2f} | EV={arr.mean():+.3f}R{cand}")
    print("=" * 108)

if __name__ == "__main__":
    actualizar_pizarron_shadow()
