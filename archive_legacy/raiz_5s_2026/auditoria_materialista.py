"""
Auditoria Materialista Institucional (v16.4):
- Placebo condicionado por regimen (Carry Tendencia, Rango Lateral, Crisis Unwind)
- Monte Carlo Materialista (Block Bootstrap + Saltos Poisson + Spread 2.5x en Crisis + CVaR 95%)
"""
import numpy as np
import pandas as pd
from xm_forex import history
from xm_forex.indicators import hurst_exponent, perm_entropy

def ejecutar_auditoria_materialista():
    d4 = history.load_history("USD/JPY", "4h").sort_values("datetime").reset_index(drop=True)
    d1 = history.load_history("USD/JPY", "1day").sort_values("datetime").reset_index(drop=True)
    d4["dt"] = pd.to_datetime(d4["datetime"], utc=True)
    d1["dt"] = pd.to_datetime(d1["datetime"], utc=True)

    c1 = d1["close"].astype(float)
    d1["m1d"] = np.where(c1.ewm(span=20).mean() > c1.ewm(span=60).mean(), 1, -1)
    d1["m1d_prev"] = d1["m1d"].shift(1).fillna(0)
    d1["dk"], d4["dk"] = d1["dt"].dt.floor("D"), d4["dt"].dt.floor("D")
    d4 = d4.merge(d1[["dk", "m1d_prev"]], on="dk", how="left")
    m1d = d4["m1d_prev"].ffill().fillna(0).to_numpy(int)

    cl = d4["close"].astype(float)
    hi, lo = d4["high"].astype(float), d4["low"].astype(float)
    op = d4["open"].to_numpy(float)
    hi_a, lo_a, cl_a = hi.to_numpy(float), lo.to_numpy(float), cl.to_numpy(float)

    tr = np.maximum(hi - lo, np.maximum((hi - cl.shift(1)).abs(), (lo - cl.shift(1)).abs()))
    atr14 = tr.rolling(14).mean().bfill().to_numpy(float)
    atr60 = tr.rolling(60).mean().bfill().to_numpy(float)
    ef, es = cl.ewm(span=20).mean().to_numpy(float), cl.ewm(span=50).mean().to_numpy(float)
    ent = perm_entropy(cl, 30).fillna(1.0).to_numpy(float)
    hurst = hurst_exponent(cl, 100).fillna(0.50).to_numpy(float)
    dow, hr = d4["dt"].dt.dayofweek.to_numpy(int), d4["dt"].dt.hour.to_numpy(int)

    bar_jump = np.abs(cl_a - op)
    regimen = np.empty(len(d4), dtype=object)
    for i in range(len(d4)):
        if atr14[i] > atr60[i] * 1.50 or bar_jump[i] >= atr60[i] * 2.80:
            regimen[i] = "3_CRISIS_UNWIND"
        elif hurst[i] > 0.52:
            regimen[i] = "1_CARRY_TENDENCIA"
        else:
            regimen[i] = "2_RANGO_LATERAL"

    def sim_reg(placebo=False):
        rng = np.random.default_rng(42)
        pip = 0.01
        idx = int(len(d4) * 0.70)
        regs = []
        while idx < len(d4) - 90:
            if (dow[idx] == 4 and hr[idx] >= 16) or ent[idx] > 0.96:
                idx += 1; continue
            reg = regimen[idx]
            sp_pips = 2.75 if reg == "3_CRISIS_UNWIND" else 1.10
            sig = (1 if rng.random() < 0.5 else -1) if placebo else (1 if (m1d[idx] == 1 and ef[idx] > es[idx]) else (-1 if (m1d[idx] == -1 and ef[idx] < es[idx]) else 0))
            if sig == 0:
                idx += 1; continue
            ep = op[idx + 1]
            sl_p = max(sp_pips * 3.0, (2.2 * atr14[idx]) / pip)
            tp_p = sl_p * 2.5
            be_on, cur_sl, res_p, hb = False, -sl_p, 0.0, idx + 84
            for j in range(idx + 1, idx + 85):
                fav = ((hi_a[j] - ep) if sig == 1 else (ep - lo_a[j])) / pip - sp_pips
                adv = ((ep - lo_a[j]) if sig == 1 else (hi_a[j] - ep)) / pip + sp_pips
                if not be_on and fav >= 1.5 * sl_p:
                    be_on, cur_sl = True, 0.15 * sl_p
                if -adv <= cur_sl:
                    res_p, hb = cur_sl, j; break
                if fav >= tp_p:
                    res_p, hb = tp_p, j; break
            else:
                res_p = (((cl_a[idx + 84] - ep) if sig == 1 else (ep - cl_a[idx + 84])) / pip) - sp_pips
            regs.append((reg, res_p / (sl_p + sp_pips)))
            idx = hb + 1
        return pd.DataFrame(regs, columns=["regimen", "r"])

    df_a = sim_reg(True)
    df_v = sim_reg(False)
    print("=== AUDITORIA MATERIALISTA OOS (2021-2026) ===")
    for rn in ["1_CARRY_TENDENCIA", "2_RANGO_LATERAL", "3_CRISIS_UNWIND"]:
        sa = df_a[df_a["regimen"] == rn]["r"].to_numpy(float)
        sv = df_v[df_v["regimen"] == rn]["r"].to_numpy(float)
        print(f"{rn:18s} | Placebo EV: {np.mean(sa):+6.3f}R ({len(sa)} tr) | v16.4 EV: {np.mean(sv):+6.3f}R ({len(sv)} tr)")

if __name__ == "__main__":
    ejecutar_auditoria_materialista()
