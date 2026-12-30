import sys
import time
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from xm_forex.indicators import perm_entropy

def cargar_usdjpy_m15_y_d1() -> tuple[pd.DataFrame, pd.DataFrame]:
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
        col_c = next((cols_low[k] for k in ("close", "price", "x", "bid") if k in cols_low), None)
        if col_t and col_c:
            sub = pd.DataFrame()
            sub["date"] = df[col_t]
            sub["close"] = pd.to_numeric(df[col_c], errors="coerce")
            sub["open"] = pd.to_numeric(df[cols_low["open"]], errors="coerce") if "open" in cols_low else sub["close"]
            sub["high"] = pd.to_numeric(df[cols_low["high"]], errors="coerce") if "high" in cols_low else sub["close"]
            sub["low"] = pd.to_numeric(df[cols_low["low"]], errors="coerce") if "low" in cols_low else sub["close"]
            sub = sub[sub["close"] > 0].dropna()
            u = "ms" if sub["date"].iloc[0] > 1e11 else "s"
            sub["date"] = pd.to_datetime(sub["date"], unit=u)
            dfs.append(sub)

    df_m1 = pd.concat(dfs, ignore_index=True).sort_values("date").drop_duplicates("date").set_index("date")
    m15 = pd.DataFrame({
        "open":  df_m1["open"].resample("15min").first(),
        "high":  df_m1["high"].resample("15min").max(),
        "low":   df_m1["low"].resample("15min").min(),
        "close": df_m1["close"].resample("15min").last(),
    }).dropna().reset_index()

    d1 = pd.DataFrame({
        "open":  df_m1["open"].resample("1D").first(),
        "high":  df_m1["high"].resample("1D").max(),
        "low":   df_m1["low"].resample("1D").min(),
        "close": df_m1["close"].resample("1D").last(),
    }).dropna().reset_index()
    return m15, d1

def detectar_senales_reales_v66(m15: pd.DataFrame, d1: pd.DataFrame) -> list[dict]:
    """Replica exactamente los filtros de evaluar_m15_base() de bot_gen1_fusion_v61.py (v66.2)."""
    h1, l1, c1 = d1["high"], d1["low"], d1["close"]
    tr1 = np.maximum(h1 - l1, np.maximum((h1 - c1.shift(1)).abs(), (l1 - c1.shift(1)).abs()))
    d1["ratio_d1"] = (tr1.rolling(14).mean() / tr1.rolling(60).mean().replace(0, np.nan)).shift(1).fillna(1.0)
    d1["dia"] = d1["date"].dt.normalize()
    mapa_d1 = dict(zip(d1["dia"], d1["ratio_d1"]))

    cl, hi, lo, op = m15["close"], m15["high"], m15["low"], m15["open"]
    tr = np.maximum(hi - lo, np.maximum((hi - cl.shift(1)).abs(), (lo - cl.shift(1)).abs()))
    m15["atr14"] = tr.rolling(14).mean()
    m15["atr60"] = tr.rolling(60).mean()
    m15["ker"] = (cl - cl.shift(10)).abs() / (cl - cl.shift(1)).abs().rolling(10).sum().replace(0, 1e-9)
    m15["ent"] = perm_entropy(cl, 30)
    m15["ef"] = cl.ewm(span=20).mean()
    m15["es"] = cl.ewm(span=50).mean()
    m15["e200"] = cl.ewm(span=200).mean()
    m15["snr"] = (m15["ef"] - m15["es"]).abs() / cl.diff().rolling(20).std().replace(0, 1e-9)

    delta = cl.diff()
    up = delta.clip(lower=0).rolling(14).mean()
    dn = (-delta.clip(upper=0)).rolling(14).mean().replace(0, 1e-9)
    m15["rsi14"] = 100.0 - (100.0 / (1.0 + up / dn))
    m15["max96"] = hi.shift(1).rolling(96).max()
    m15["min96"] = lo.shift(1).rolling(96).min()

    m15["r"] = np.log(cl / cl.shift(1))
    m15["sig_ewma"] = m15["r"].ewm(span=60, adjust=False).std(bias=False)

    senales = []
    pip_sz = 0.01
    for i in range(250, len(m15) - 45):
        dt = m15["date"].iloc[i]
        dow, hr = dt.weekday(), dt.hour
        if not (0 <= dow <= 3) or not (12 <= hr < 16):
            continue
        if mapa_d1.get(dt.normalize(), 1.0) < 0.60:
            continue

        atr14 = float(m15["atr14"].iloc[i])
        atr60 = float(m15["atr60"].iloc[i])
        if np.isnan(atr14) or np.isnan(atr60) or (atr14 / pip_sz) < 10.0 or (atr14 / max(1e-9, atr60)) <= 1.18:
            continue

        ker = float(m15["ker"].iloc[i])
        ent = float(m15["ent"].iloc[i])
        c_act, o_act = float(cl.iloc[i]), float(op.iloc[i])
        if ent > 0.96 or ker < 0.26 or abs(c_act - o_act) / max(1e-9, atr14) > 0.85:
            continue

        ef, es, e200 = float(m15["ef"].iloc[i]), float(m15["es"].iloc[i]), float(m15["e200"].iloc[i])
        snr = float(m15["snr"].iloc[i])
        req_snr = (0.65 if ker >= 0.35 else 0.80) + 0.03
        if dow == 0:
            req_snr = max(req_snr, 0.98)
        if abs(ef - es) < 0.15 * atr14 or snr < req_snr:
            continue

        sig = 1 if (ef > es and c_act > e200 and c_act > o_act) else (-1 if (ef < es and c_act < e200 and c_act < o_act) else 0)
        if sig == 0:
            continue

        rsi14 = float(m15["rsi14"].iloc[i])
        if (sig == 1 and rsi14 < 55.0) or (sig == -1 and rsi14 > 45.0):
            continue

        r24 = (sig == 1 and c_act > float(m15["max96"].iloc[i])) or (sig == -1 and c_act < float(m15["min96"].iloc[i]))
        mult_calidad = (1.35 if r24 else 1.0) * (1.25 if snr >= 1.10 else 1.0)
        sig_ew = float(m15["sig_ewma"].iloc[i])

        radio_68_2h = c_act * (np.exp(1.0 * sig_ew * np.sqrt(8.0)) - 1.0)
        radio_68_8h = c_act * (np.exp(1.0 * sig_ew * np.sqrt(32.0)) - 1.0)

        senales.append({
            "idx": i,
            "date": dt,
            "sig": sig,
            "p0": c_act,
            "atr14": atr14,
            "mult_calidad": mult_calidad,
            "radio_68_2h": radio_68_2h,
            "radio_68_8h": radio_68_8h,
        })
    return senales

def simular_gestion_v66(m15: pd.DataFrame, senales: list[dict], modo: str) -> dict:
    """Simula la piramidacion exacta de v66.2 (PYR1 2.2x, PYR2 1.5x, PYR3 1.0x + BE + Trailing + TS_3H) y escalada 20x."""
    hi = m15["high"].values
    lo = m15["low"].values
    cl = m15["close"].values
    pip_sz = 0.01

    resultados_r = []
    cooldown_idx = 0

    for s in senales:
        i = s["idx"]
        if i < cooldown_idx:
            continue

        p0 = s["p0"]
        atr = s["atr14"]
        sig = s["sig"]

        if modo == "V0_v66_Estatico":
            sl_d = max(10.0 * pip_sz, 2.75 * atr)
            g1, g2, g3 = 0.75, 2.00, 3.20
        elif modo == "V1_ModB_Puro_EWMA":
            sl_d = max(10.0 * pip_sz, s["radio_68_2h"])
            g1, g2, g3 = 0.75, 2.00, 3.20
        else:
            sl_d = max(10.0 * pip_sz, min(3.50 * atr, max(1.75 * atr, s["radio_68_2h"])))
            ratio_cono = s["radio_68_8h"] / max(1e-9, sl_d)
            escala_tp = min(1.25, max(0.80, ratio_cono / 2.20))
            g1, g2, g3 = 0.75 * escala_tp, 2.00 * escala_tp, 3.20 * escala_tp

        sl_madre = p0 - sig * sl_d
        posiciones = [[p0, sl_madre, 1.0, False]]
        pnl_total_r = -0.06
        pyr1 = pyr2 = pyr3 = False
        velas_dur = 40

        for k in range(1, 41):
            idx_k = i + k
            hk, lk, ck = float(hi[idx_k]), float(lo[idx_k]), float(cl[idx_k])

            vivas = []
            for p_in, sl_p, peso, es_p in posiciones:
                if (sig == 1 and lk <= sl_p) or (sig == -1 and hk >= sl_p):
                    pnl_total_r += peso * (sig * (sl_p - p_in) / sl_d) - (0.04 * peso)
                else:
                    vivas.append([p_in, sl_p, peso, es_p])
            posiciones = vivas
            if not posiciones:
                velas_dur = k
                break

            if k >= 12:
                pnl_flot = sum(peso * (sig * (ck - p_in) / sl_d) for p_in, _, peso, _ in posiciones)
                if pnl_flot < 0:
                    pnl_total_r += pnl_flot - 0.04 * sum(x[2] for x in posiciones)
                    velas_dur = k
                    break

            pr_favorable = hk if sig == 1 else lk
            r_act = sig * (pr_favorable - p0) / sl_d

            if r_act >= g1 and not pyr1:
                pyr1 = True
                be1 = p0 + sig * (0.15 * sl_d)
                for pos in posiciones:
                    if (sig == 1 and pos[1] < be1) or (sig == -1 and pos[1] > be1):
                        pos[1] = be1
                posiciones.append([ck, be1, 2.20, True])

            if r_act >= g2 and not pyr2:
                pyr2 = True
                be2 = p0 + sig * (1.35 * sl_d)
                for pos in posiciones:
                    if (sig == 1 and pos[1] < be2) or (sig == -1 and pos[1] > be2):
                        pos[1] = be2
                posiciones.append([ck, be2, 1.50, True])

            if r_act >= g3 and not pyr3:
                pyr3 = True
                be3 = p0 + sig * (2.60 * sl_d)
                for pos in posiciones:
                    if (sig == 1 and pos[1] < be3) or (sig == -1 and pos[1] > be3):
                        pos[1] = be3
                posiciones.append([ck, be3, 1.00, True])

            if r_act >= 2.20:
                tr_m = 0.35 if r_act >= 4.20 else (0.55 if r_act >= 3.20 else 0.80)
                cand_sl = ck - sig * (tr_m * atr)
                for pos in posiciones:
                    if (sig == 1 and cand_sl > pos[1]) or (sig == -1 and cand_sl < pos[1]):
                        pos[1] = cand_sl
        else:
            ck_fin = float(cl[i + 40])
            pnl_total_r += sum(peso * (sig * (ck_fin - p_in) / sl_d - 0.04) for p_in, _, peso, _ in posiciones)

        resultados_r.append(pnl_total_r)
        cooldown_idx = i + max(4, velas_dur // 2)

    r_arr = np.asarray(resultados_r, dtype=float)
    wins = r_arr[r_arr > 0]
    losses = r_arr[r_arr <= 0]
    wr = len(wins) / max(1, len(r_arr)) * 100.0
    pf = float(wins.sum() / abs(losses.sum())) if len(losses) > 0 and abs(losses.sum()) > 0 else 99.0

    rng = np.random.default_rng(42)
    coronados = 0
    dias_corona = []
    trades_por_dia = max(0.3, len(r_arr) / 500.0)
    for _ in range(5000):
        cap = 3000.0
        bov = 0.0
        p1 = p2 = False
        for step in range(1, 600):
            rk = 0.18 if not p2 else 0.32
            ret_r = float(rng.choice(r_arr))
            cap = max(0.0, cap + cap * rk * ret_r)
            if not p1 and cap >= 5000.0:
                p1 = True
                bov += 1500.0
                cap -= 1500.0
            if p1 and not p2 and cap >= 7000.0:
                p2 = True
                bov += 1500.0
                cap -= 1500.0
            if (cap + bov) >= 60000.0:
                coronados += 1
                dias_corona.append(step / trades_por_dia)
                break
            if (cap + bov) < 450.0:
                break

    prob_20x = coronados / 5000.0 * 100.0
    med_dias = float(np.median(dias_corona)) if dias_corona else 999.0
    return {
        "trades": len(r_arr),
        "wr": wr,
        "pf": pf,
        "exp_r": float(np.mean(r_arr)),
        "suma_r": float(np.sum(r_arr)),
        "prob_20x": prob_20x,
        "med_dias_20x": med_dias,
    }

if __name__ == "__main__":
    t0 = time.perf_counter()
    m15, d1 = cargar_usdjpy_m15_y_d1()
    senales = detectar_senales_reales_v66(m15, d1)
    print("=" * 106)
    print(f" BACKTEST EN RAM CON REGLAS EXACTAS DE bot_gen1_fusion_v61.py (v66.2) | USDJPY M15 | Senales: {len(senales)}")
    print("=" * 106)
    print(" Variante                         | Trades | WinRate | ProfitFactor | Expectancy | Suma_R  | Prob_20x | Med_Dias")
    print("-" * 106)
    for modo in ("V0_v66_Estatico", "V1_ModB_Puro_EWMA", "V2_ModB_Hibrido_Acotado"):
        res = simular_gestion_v66(m15, senales, modo)
        print(f" {modo:32s} | {res['trades']:6d} | {res['wr']:6.1f}% | {res['pf']:12.2f} | {res['exp_r']:+9.3f}R | "
              f"{res['suma_r']:+7.1f}R | {res['prob_20x']:6.1f}% | {res['med_dias_20x']:6.1f} d")
    print("=" * 106)
    print(f"[TIEMPO TOTAL EN RAM]: {(time.perf_counter() - t0):.2f} segundos")
