import sys
import time
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data" / "nuevos_activos_dt"
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from xm_forex.indicators import perm_entropy

NUEVOS_CFG = {
    "BTCUSD": {"spread_px": 10.00, "sl_min_px": 180.0, "es_cripto": True},
    "ETHUSD": {"spread_px": 1.50,  "sl_min_px": 12.0,  "es_cripto": True},
    "SOLUSD": {"spread_px": 0.25,  "sl_min_px": 1.40,  "es_cripto": True},
    "EURUSD": {"spread_px": 0.00012, "sl_min_px": 0.0012, "es_cripto": False},
    "GBPUSD": {"spread_px": 0.00013, "sl_min_px": 0.0015, "es_cripto": False},
    "AUDUSD": {"spread_px": 0.00015, "sl_min_px": 0.0011, "es_cripto": False},
}

def evaluar_nuevo_activo(sym: str, cfg: dict, solo_horario_liquido: bool = True) -> dict:
    df = pd.read_parquet(DATA_DIR / f"{sym}_M15.parquet").sort_values("date").reset_index(drop=True)
    cl, hi, lo, op = df["close"], df["high"], df["low"], df["open"]

    tr = np.maximum(hi - lo, np.maximum((hi - cl.shift(1)).abs(), (lo - cl.shift(1)).abs()))
    atr14 = tr.rolling(14).mean().values
    atr60 = tr.rolling(60).mean().values
    ef = cl.ewm(span=20).mean().values
    es = cl.ewm(span=50).mean().values
    e200 = cl.ewm(span=200).mean().values
    snr = ((cl.ewm(span=20).mean() - cl.ewm(span=50).mean()).abs() / cl.diff().rolling(20).std().replace(0, 1e-9)).values
    ker = ((cl - cl.shift(10)).abs() / (cl - cl.shift(1)).abs().rolling(10).sum().replace(0, 1e-9)).values
    ent = perm_entropy(cl, 30).values

    delta = cl.diff()
    rsi14 = (100.0 - (100.0 / (1.0 + delta.clip(lower=0).rolling(14).mean() / (-delta.clip(upper=0)).rolling(14).mean().replace(0, 1e-9)))).values

    r = np.log(cl / cl.shift(1))
    sig_ew = r.ewm(span=60, adjust=False).std(bias=False).values
    rc_2h = (cl * (np.exp(1.0 * pd.Series(sig_ew) * np.sqrt(8.0)) - 1.0)).values
    rl_8h = (cl * (np.exp(1.0 * pd.Series(sig_ew) * np.sqrt(32.0)) - 1.0)).values

    dates = df["date"].values
    trades = []
    cooldown = 0

    for i in range(210, len(df) - 36):
        if i < cooldown:
            continue
        dt = pd.Timestamp(dates[i])

        if not cfg["es_cripto"]:
            if not (0 <= dt.weekday() <= 3 and 7 <= dt.hour < 16):
                continue
        elif solo_horario_liquido:
            if not (12 <= dt.hour <= 23):
                continue

        a14, a60 = float(atr14[i]), float(atr60[i])
        if np.isnan(a14) or a14 <= 0 or (a14 / max(1e-9, a60)) <= 1.18:
            continue
        if ent[i] > 0.96 or ker[i] < 0.28 or snr[i] < 0.80:
            continue

        c_act, o_act = float(cl.iloc[i]), float(op.iloc[i])
        if abs(c_act - o_act) / max(1e-9, a14) > 0.85:
            continue

        sig = 0
        if ef[i] > es[i] and c_act > e200[i] and c_act > o_act and rsi14[i] >= 55.0:
            sig = 1
        elif ef[i] < es[i] and c_act < e200[i] and c_act < o_act and rsi14[i] <= 45.0:
            sig = -1
        if sig == 0:
            continue

        sl_d = max(cfg["sl_min_px"], min(3.50 * a14, max(1.75 * a14, float(rc_2h[i]))))
        esc_tp = min(1.25, max(0.80, (float(rl_8h[i]) / max(1e-9, sl_d)) / 2.00))
        g1, g2, g3 = 0.85 * esc_tp, 2.00 * esc_tp, 3.20 * esc_tp

        sl_px = c_act - sig * sl_d
        tp1_px = c_act + sig * g1 * sl_d
        tp2_px = c_act + sig * g2 * sl_d
        tp3_px = c_act + sig * g3 * sl_d

        fric_r = cfg["spread_px"] / sl_d
        pnl_r = -fric_r
        peso = 1.00
        sl_act = sl_px
        t1 = t2 = False
        dur = 32

        for k in range(1, 33):
            hk, lk, ck = float(hi.iloc[i + k]), float(lo.iloc[i + k]), float(cl.iloc[i + k])
            if (sig == 1 and lk <= sl_act) or (sig == -1 and hk >= sl_act):
                pnl_r += peso * (sig * (sl_act - c_act) / sl_d)
                dur = k
                break
            if k >= 12 and not t1 and (sig * (ck - c_act) / sl_d) < 0:
                pnl_r += peso * (sig * (ck - c_act) / sl_d)
                dur = k
                break
            if not t1 and ((sig == 1 and hk >= tp1_px) or (sig == -1 and lk <= tp1_px)):
                t1 = True
                pnl_r += 0.25 * g1
                peso = 0.75
                sl_act = c_act + sig * 0.15 * sl_d
            if t1 and not t2 and ((sig == 1 and hk >= tp2_px) or (sig == -1 and lk <= tp2_px)):
                t2 = True
                c2 = peso * 0.35
                pnl_r += c2 * g2
                peso -= c2
                sl_act = c_act + sig * 1.10 * sl_d
            if t2 and ((sig == 1 and hk >= tp3_px) or (sig == -1 and lk <= tp3_px)):
                pnl_r += peso * g3
                dur = k
                break
        else:
            pnl_r += peso * (sig * (float(cl.iloc[i + 32]) - c_act) / sl_d)

        trades.append({"dt": dt, "pnl_r": pnl_r, "fric_pct": fric_r * 100.0})
        cooldown = i + max(4, dur // 2)

    df_t = pd.DataFrame(trades)
    semanas = max(1.0, (df["date"].iloc[-1] - df["date"].iloc[0]).days / 7.0)
    r = df_t["pnl_r"].values
    w, l = r[r > 0], r[r <= 0]
    pf = float(w.sum() / abs(l.sum())) if len(l) > 0 and abs(l.sum()) > 0 else 99.0
    return {
        "trades": len(r),
        "por_sem": len(r) / semanas,
        "fric_pct": float(df_t["fric_pct"].mean()),
        "wr": len(w) / len(r) * 100.0,
        "pf": pf,
        "exp_r": float(np.mean(r)),
        "suma_r": float(np.sum(r)),
    }

if __name__ == "__main__":
    t0 = time.perf_counter()
    print("=" * 112)
    print(" TORNEO EN RAM DE NUEVOS ACTIVOS XM: CRIPTOS (BTC, ETH, SOL) Y FOREX MAJORS (EURUSD, GBPUSD, AUDUSD)")
    print("=" * 112)
    print(" Activo   | Modalidad           | Trades | Trades/Sem | Spread/SL | WinRate |   PF | Expectancy | Suma_R")
    print("-" * 112)
    for sym, cfg in NUEVOS_CFG.items():
        if cfg["es_cripto"]:
            for mod_nom, solo_liq in [("24/7 Continuo", False), ("Horario NY/Tarde", True)]:
                res = evaluar_nuevo_activo(sym, cfg, solo_liq)
                print(f" {sym:8s} | {mod_nom:19s} | {res['trades']:6d} | {res['por_sem']:10.2f} | {res['fric_pct']:7.1f}% | "
                      f"{res['wr']:6.1f}% | {res['pf']:4.2f} | {res['exp_r']:+9.3f}R | {res['suma_r']:+7.1f}R")
        else:
            res = evaluar_nuevo_activo(sym, cfg, True)
            print(f" {sym:8s} | {'Londres+NY (01-10h)':19s} | {res['trades']:6d} | {res['por_sem']:10.2f} | {res['fric_pct']:7.1f}% | "
                  f"{res['wr']:6.1f}% | {res['pf']:4.2f} | {res['exp_r']:+9.3f}R | {res['suma_r']:+7.1f}R")
    print("=" * 112)
    print(f"[TIEMPO TOTAL TORNEO NUEVOS ACTIVOS EN RAM]: {(time.perf_counter() - t0):.2f} segundos")
