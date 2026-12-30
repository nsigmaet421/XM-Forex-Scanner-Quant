import sys
import time
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data" / "portafolio_7_activos"
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from xm_forex.indicators import perm_entropy

PIP_SIZE = {
    "GOLD": 0.10, "SILVER": 0.01, "USDJPY": 0.01,
    "EURJPY": 0.01, "GBPJPY": 0.01, "CHFJPY": 0.01, "CADJPY": 0.01,
}

def _prep_df(df: pd.DataFrame, span_ewma: int, p_corto: int, p_largo: int) -> pd.DataFrame:
    df = df.copy().sort_values("date").reset_index(drop=True)
    cl, hi, lo = df["close"], df["high"], df["low"]
    tr = np.maximum(hi - lo, np.maximum((hi - cl.shift(1)).abs(), (lo - cl.shift(1)).abs()))
    df["atr14"] = tr.rolling(14).mean()
    df["atr60"] = tr.rolling(60).mean()
    df["ef"] = cl.ewm(span=20).mean()
    df["es"] = cl.ewm(span=50).mean()
    df["e200"] = cl.ewm(span=200).mean()
    df["snr"] = (df["ef"] - df["es"]).abs() / cl.diff().rolling(20).std().replace(0, 1e-9)
    df["ker"] = (cl - cl.shift(10)).abs() / (cl - cl.shift(1)).abs().rolling(10).sum().replace(0, 1e-9)
    df["r"] = np.log(cl / cl.shift(1))
    df["sig_ewma"] = df["r"].ewm(span=span_ewma, adjust=False).std(bias=False)
    df["rc"] = cl * (np.exp(1.0 * df["sig_ewma"] * np.sqrt(p_corto)) - 1.0)
    df["rl"] = cl * (np.exp(1.0 * df["sig_ewma"] * np.sqrt(p_largo)) - 1.0)
    return df

def extraer_senales_portafolio() -> dict[str, tuple[pd.DataFrame, list[dict]]]:
    """Extrae los 27 canales exactos de evaluar_m15_base() y evaluar_canales_paralelos() sobre los 7 activos."""
    canales_out: dict[str, tuple[pd.DataFrame, list[dict]]] = {}

    # 1. M15_BASE (12 combinaciones simbolo-sesion)
    m15_specs = [
        ("GOLD",   15.0, "LON", 6,  11, 0.00, 0.26),
        ("EURJPY", 10.0, "LON", 7,  11, 0.95, 0.26),
        ("GBPJPY", 14.0, "LON", 7,  11, 0.95, 0.26),
        ("CHFJPY", 10.0, "LON", 7,  11, 1.00, 0.26),
        ("CADJPY", 10.0, "LON", 7,  11, 1.00, 0.26),
        ("USDJPY", 10.0, "NY",  12, 16, 0.00, 0.26),
        ("GOLD",   15.0, "NY",  12, 16, 0.00, 0.26),
        ("EURJPY", 10.0, "JNY", 12, 16, 1.20, 0.30),
        ("GBPJPY", 14.0, "JNY", 12, 16, 1.20, 0.30),
        ("CHFJPY", 10.0, "JNY", 12, 16, 1.25, 0.30),
        ("CADJPY", 10.0, "JNY", 12, 16, 1.25, 0.30),
        ("SILVER", 12.0, "SLV", 6,  15, 0.00, 0.26),
    ]

    cache_m15 = {}
    mapa_d1_all = {}
    for sym in PIP_SIZE:
        d1 = pd.read_parquet(DATA_DIR / f"{sym}_D1.parquet")
        tr1 = np.maximum(d1["high"] - d1["low"], np.maximum((d1["high"] - d1["close"].shift(1)).abs(), (d1["low"] - d1["close"].shift(1)).abs()))
        d1["ratio_d1"] = (tr1.rolling(14).mean() / tr1.rolling(60).mean().replace(0, np.nan)).shift(1).fillna(1.0)
        mapa_d1_all[sym] = dict(zip(d1["date"].dt.normalize(), d1["ratio_d1"]))

        m15 = _prep_df(pd.read_parquet(DATA_DIR / f"{sym}_M15.parquet"), 60, 8, 32)
        m15["ent"] = perm_entropy(m15["close"], 30)
        delta = m15["close"].diff()
        m15["rsi14"] = 100.0 - (100.0 / (1.0 + delta.clip(lower=0).rolling(14).mean() / (-delta.clip(upper=0)).rolling(14).mean().replace(0, 1e-9)))
        m15["max96"] = m15["high"].shift(1).rolling(96).max()
        m15["min96"] = m15["low"].shift(1).rolling(96).min()
        cache_m15[sym] = m15

    for sym, min_pips, ses, h_ini, h_fin, min_snr_ex, ker_ex in m15_specs:
        m15 = cache_m15[sym]
        pip_sz = PIP_SIZE[sym]
        sens = []
        for i in range(210, len(m15) - 45):
            dt = m15["date"].iloc[i]
            if not (0 <= dt.weekday() <= 3 and h_ini <= dt.hour < h_fin):
                continue
            if mapa_d1_all[sym].get(dt.normalize(), 1.0) < 0.60:
                continue
            atr14, atr60 = float(m15["atr14"].iloc[i]), float(m15["atr60"].iloc[i])
            if np.isnan(atr14) or (atr14 / pip_sz) < min_pips or (atr14 / max(1e-9, atr60)) <= 1.18:
                continue
            ker, ent = float(m15["ker"].iloc[i]), float(m15["ent"].iloc[i])
            c_act, o_act = float(m15["close"].iloc[i]), float(m15["open"].iloc[i])
            if ent > 0.96 or ker < ker_ex or abs(c_act - o_act) / max(1e-9, atr14) > 0.85:
                continue
            ef, es, e200, snr = float(m15["ef"].iloc[i]), float(m15["es"].iloc[i]), float(m15["e200"].iloc[i]), float(m15["snr"].iloc[i])
            req_snr = max(min_snr_ex, (0.65 if ker >= 0.35 else 0.80)) + 0.03
            if dt.weekday() == 0:
                req_snr = max(req_snr, 0.98)
            if abs(ef - es) < 0.15 * atr14 or snr < req_snr:
                continue
            sig = 1 if (ef > es and c_act > e200 and c_act > o_act) else (-1 if (ef < es and c_act < e200 and c_act < o_act) else 0)
            rsi = float(m15["rsi14"].iloc[i])
            if sig == 0 or (sig == 1 and rsi < 55.0) or (sig == -1 and rsi > 45.0):
                continue
            r24 = (sig == 1 and c_act > float(m15["max96"].iloc[i])) or (sig == -1 and c_act < float(m15["min96"].iloc[i]))
            mult = (1.35 if r24 else 1.0) * (1.25 if snr >= 1.10 else 1.0)
            sens.append({"idx": i, "date": dt, "sym": sym, "ses": ses, "sig": sig, "p0": c_act, "atr14": atr14, "mult": mult, "r24": r24, "rc": float(m15["rc"].iloc[i]), "rl": float(m15["rl"].iloc[i])})
        canales_out[f"{sym}_M15_{ses}"] = (m15, sens)

    # 2. Canales Paralelos (15 combinaciones: M5_APER, M30_CONT, H1_TEND)
    par_specs = [
        ("M5_APER",  "M5", 72, "GOLD",    6,  8,  8.0, 0.35, 0.90, "LON", 24, 96),
        ("M5_APER",  "M5", 72, "USDJPY", 12, 14,  5.0, 0.35, 0.90, "NY",  24, 96),
        ("M5_APER",  "M5", 72, "SILVER",  7, 10,  8.0, 0.35, 0.90, "SLV", 24, 96),
        ("M5_APER",  "M5", 72, "EURJPY",  7,  9,  6.0, 0.35, 1.00, "LON", 24, 96),
        ("M5_APER",  "M5", 72, "GBPJPY",  7,  9,  8.0, 0.35, 1.00, "LON", 24, 96),
        ("M5_APER",  "M5", 72, "CHFJPY",  7,  9,  6.0, 0.35, 1.00, "LON", 24, 96),
        ("M5_APER",  "M5", 72, "CADJPY",  7,  9,  6.0, 0.35, 1.00, "LON", 24, 96),
        ("M30_CONT", "H1", 24, "GOLD",    8, 12, 22.0, 0.35, 0.95, "LON",  2,  8),
        ("M30_CONT", "H1", 24, "USDJPY", 13, 17, 15.0, 0.35, 0.95, "NY",   2,  8),
        ("M30_CONT", "H1", 24, "EURJPY",  8, 12, 12.0, 0.35, 1.00, "LON",  2,  8),
        ("M30_CONT", "H1", 24, "GBPJPY",  8, 12, 16.0, 0.35, 1.00, "LON",  2,  8),
        ("M30_CONT", "H1", 24, "CHFJPY",  8, 12, 12.0, 0.35, 1.00, "LON",  2,  8),
        ("M30_CONT", "H1", 24, "CADJPY",  8, 12, 12.0, 0.35, 1.00, "LON",  2,  8),
        ("H1_TEND",  "H1", 24, "GOLD",    7, 17, 30.0, 0.35, 1.00, "ALL",  2,  8),
        ("H1_TEND",  "H1", 24, "USDJPY",  7, 17, 20.0, 0.35, 1.00, "ALL",  2,  8),
    ]

    cache_tf = {}
    for cname, tf_code, m24, sym, h_ini, h_fin, min_pips, ker_m, snr_m, ses, pc, pl in par_specs:
        key_c = (sym, tf_code)
        if key_c not in cache_tf:
            df_t = _prep_df(pd.read_parquet(DATA_DIR / f"{sym}_{tf_code}.parquet"), 60, pc, pl)
            df_t["max24"] = df_t["high"].shift(1).rolling(m24).max()
            df_t["min24"] = df_t["low"].shift(1).rolling(m24).min()
            cache_tf[key_c] = df_t
        df_t = cache_tf[key_c]
        pip_sz = PIP_SIZE[sym]
        sens = []
        for i in range(210, len(df_t) - 45):
            dt = df_t["date"].iloc[i]
            if not (0 <= dt.weekday() <= 3 and h_ini <= dt.hour < h_fin):
                continue
            atr14, atr60 = float(df_t["atr14"].iloc[i]), float(df_t["atr60"].iloc[i])
            ker, snr = float(df_t["ker"].iloc[i]), float(df_t["snr"].iloc[i])
            if np.isnan(atr14) or (atr14 / pip_sz) < min_pips or (atr14 / max(1e-9, atr60)) <= 1.20 or ker < ker_m or snr < snr_m:
                continue
            c_ult, ef, es, e200 = float(df_t["close"].iloc[i]), float(df_t["ef"].iloc[i]), float(df_t["es"].iloc[i]), float(df_t["e200"].iloc[i])
            sig = 1 if (ef > es and c_ult > e200 and c_ult > float(df_t["max24"].iloc[i])) else (-1 if (ef < es and c_ult < e200 and c_ult < float(df_t["min24"].iloc[i])) else 0)
            if sig != 0:
                sens.append({"idx": i, "date": dt, "sym": sym, "ses": ses, "sig": sig, "p0": c_ult, "atr14": atr14, "mult": 1.35 * 1.25, "r24": True, "rc": float(df_t["rc"].iloc[i]), "rl": float(df_t["rl"].iloc[i])})
        canales_out[f"{sym}_{cname}"] = (df_t, sens)

    return canales_out

def simular_portafolio_completo(canales_out: dict[str, tuple[pd.DataFrame, list[dict]]], modo: str) -> dict:
    """Simula cronologicamente los 7 activos y 27 canales con todas las reglas de capital de v66.2."""
    todos_eventos = []

    for cname, (df_tf, sens) in canales_out.items():
        hi = df_tf["high"].values
        lo = df_tf["low"].values
        cl = df_tf["close"].values
        dates = df_tf["date"].values
        cooldown_idx = 0

        for s in sens:
            i = s["idx"]
            if i < cooldown_idx or (i + 40) >= len(df_tf):
                continue

            sym = s["sym"]
            pip_sz = PIP_SIZE[sym]
            p0, atr, sig = s["p0"], s["atr14"], s["sig"]

            if modo == "V0_v66_Estatico":
                sl_d = max(10.0 * pip_sz, 2.75 * atr)
                g1, g2, g3 = 0.75, 2.00, 3.20
            else:
                sl_d = max(10.0 * pip_sz, min(3.50 * atr, max(1.75 * atr, s["rc"])))
                esc = min(1.25, max(0.80, (s["rl"] / max(1e-9, sl_d)) / 2.20))
                g1, g2, g3 = 0.75 * esc, 2.00 * esc, 3.20 * esc

            sl_m = p0 - sig * sl_d
            posiciones = [[p0, sl_m, 1.0]]
            pnl_r = -0.05  # spread/friccion
            pyr1 = pyr2 = pyr3 = False
            dur = 40

            for k in range(1, 41):
                hk, lk, ck = float(hi[i + k]), float(lo[i + k]), float(cl[i + k])
                vivas = []
                for p_in, sl_p, peso in posiciones:
                    if (sig == 1 and lk <= sl_p) or (sig == -1 and hk >= sl_p):
                        pnl_r += peso * (sig * (sl_p - p_in) / sl_d) - 0.03 * peso
                    else:
                        vivas.append([p_in, sl_p, peso])
                posiciones = vivas
                if not posiciones:
                    dur = k
                    break

                if k >= 12:
                    flot = sum(peso * (sig * (ck - p_in) / sl_d) for p_in, _, peso in posiciones)
                    if flot < 0:
                        pnl_r += flot - 0.03 * sum(x[2] for x in posiciones)
                        dur = k
                        break

                r_act = sig * ((hk if sig == 1 else lk) - p0) / sl_d
                if r_act >= g1 and not pyr1:
                    pyr1 = True
                    be1 = p0 + sig * 0.15 * sl_d
                    for pos in posiciones:
                        pos[1] = max(pos[1], be1) if sig == 1 else min(pos[1], be1)
                    posiciones.append([ck, be1, 2.20])
                if r_act >= g2 and not pyr2:
                    pyr2 = True
                    be2 = p0 + sig * 1.35 * sl_d
                    for pos in posiciones:
                        pos[1] = max(pos[1], be2) if sig == 1 else min(pos[1], be2)
                    posiciones.append([ck, be2, 1.50])
                if r_act >= g3 and not pyr3:
                    pyr3 = True
                    be3 = p0 + sig * 2.60 * sl_d
                    for pos in posiciones:
                        pos[1] = max(pos[1], be3) if sig == 1 else min(pos[1], be3)
                    posiciones.append([ck, be3, 1.00])
                if r_act >= 2.20:
                    tr_m = 0.35 if r_act >= 4.20 else (0.55 if r_act >= 3.20 else 0.80)
                    cand = ck - sig * tr_m * atr
                    for pos in posiciones:
                        pos[1] = max(pos[1], cand) if sig == 1 else min(pos[1], cand)
            else:
                ck_f = float(cl[i + 40])
                pnl_r += sum(peso * (sig * (ck_f - p_in) / sl_d - 0.03) for p_in, _, peso in posiciones)

            todos_eventos.append({
                "date_in": pd.Timestamp(dates[i]),
                "date_out": pd.Timestamp(dates[i + dur]),
                "sym": sym,
                "canal": cname,
                "ses": s["ses"],
                "mult": s["mult"],
                "r24": s["r24"],
                "pnl_r": pnl_r,
            })
            cooldown_idx = i + max(4, dur // 2)

    df_ev = pd.DataFrame(todos_eventos).sort_values("date_in").reset_index(drop=True)
    r_arr = df_ev["pnl_r"].values
    wins = r_arr[r_arr > 0]
    losses = r_arr[r_arr <= 0]
    wr = len(wins) / max(1, len(r_arr)) * 100.0
    pf = float(wins.sum() / abs(losses.sum())) if len(losses) > 0 and abs(losses.sum()) > 0 else 99.0

    # Desglose por activo
    por_sym = {}
    for sym, grp in df_ev.groupby("sym"):
        rs = grp["pnl_r"].values
        ws, ls = rs[rs > 0], rs[rs <= 0]
        pfs = float(ws.sum() / abs(ls.sum())) if len(ls) > 0 and abs(ls.sum()) > 0 else 99.0
        por_sym[sym] = (len(rs), len(ws) / len(rs) * 100.0, pfs, float(np.sum(rs)))

    # Simulacion Monte Carlo N=10,000 de escalada $3,000 -> $60,000 MXN con Boveda Pareto + Kelly Bayesiano + Hawkes
    rng = np.random.default_rng(42)
    n_ev = len(df_ev)
    dias_span = max(1.0, (df_ev["date_in"].iloc[-1] - df_ev["date_in"].iloc[0]).total_seconds() / 86400.0)
    trades_dia = max(0.5, n_ev / dias_span)

    coronados = 0
    supervivientes = 0
    dias_20x = []

    for _ in range(10_000):
        c_ini = 3000.0
        cart = 3000.0
        bov = 0.0
        p1 = p2 = p3 = False
        rneg = 0
        p_post = 0.50
        hawkes = False

        idx_seq = rng.integers(0, n_ev, size=500)
        for step, idx_e in enumerate(idx_seq, 1):
            row_r = float(r_arr[idx_e])
            if not p2:
                gan = max(0.0, (cart + bov) - c_ini)
                rk_b = 0.145 + (0.36 - 0.145) * min(1.0, gan / 4000.0)
            else:
                rk_b = 0.46 if cart >= 8000.0 else 0.36

            bayes_m = 1.20 if p_post >= 0.58 else (0.75 if p_post < 0.40 else 1.00)
            hawkes_m = 1.25 if hawkes else 1.00
            we_m = 0.25 if rneg >= 4 else (0.50 if rneg >= 2 else 1.00)
            rk_pct = min(0.76, rk_b * 0.75 * bayes_m * hawkes_m * we_m)

            pnl_mxn = cart * rk_pct * row_r
            cart = max(0.0, cart + pnl_mxn)
            p_post = 0.75 * p_post + 0.25 * (1.0 if pnl_mxn > 0 else 0.0)
            hawkes = bool(pnl_mxn >= c_ini * 0.25)
            rneg = 0 if pnl_mxn > 0 else (rneg + 1)

            if not p1 and cart >= 5000.0:
                p1 = True
                bov += 1500.0
                cart -= 1500.0
            if p1 and not p2 and cart >= 7000.0:
                p2 = True
                bov += 1500.0
                cart -= 1500.0
            if p2 and not p3 and cart >= 32000.0:
                p3 = True
                bov += 6000.0
                cart -= 6000.0
            if cart < 480.0 and bov >= 1000.0:
                bov -= 1000.0
                cart += 1000.0
                rneg = 0

            if (cart + bov) >= 60000.0:
                coronados += 1
                supervivientes += 1
                dias_20x.append(step / trades_dia)
                break
            if (cart + bov) < 450.0:
                break
        else:
            supervivientes += 1

    return {
        "trades": n_ev,
        "wr": wr,
        "pf": pf,
        "exp_r": float(np.mean(r_arr)),
        "suma_r": float(np.sum(r_arr)),
        "por_sym": por_sym,
        "surv_pct": supervivientes / 100.0,
        "meta_20x_pct": coronados / 100.0,
        "p25_d": float(np.percentile(dias_20x, 25)) if dias_20x else 999.0,
        "med_d": float(np.median(dias_20x)) if dias_20x else 999.0,
        "p75_d": float(np.percentile(dias_20x, 75)) if dias_20x else 999.0,
    }

if __name__ == "__main__":
    t0 = time.perf_counter()
    canales_out = extraer_senales_portafolio()
    print("=" * 112)
    print(" SIMULACION PORTAFOLIO COMPLETO 7 ACTIVOS REALES XM (27 CANALES | N=10,000 MONTE CARLO)")
    print("=" * 112)
    print(" Variante                 | Trades | WinRate | ProfitFactor | Expectancy | Suma_R   | Surv%  | Meta20x% | P25/Med/P75")
    print("-" * 112)

    for modo in ("V0_v66_Estatico", "V2_ModB_Hibrido_Acotado"):
        r = simular_portafolio_completo(canales_out, modo)
        print(f" {modo:24s} | {r['trades']:6d} | {r['wr']:6.1f}% | {r['pf']:12.2f} | {r['exp_r']:+9.3f}R | "
              f"{r['suma_r']:+8.1f}R | {r['surv_pct']:5.1f}% | {r['meta_20x_pct']:7.1f}% | "
              f"{r['p25_d']:4.1f}/{r['med_d']:4.1f}/{r['p75_d']:4.1f}d")
        print("   Desglose por simbolo:")
        for sym, (cnt, wrs, pfs, sums) in sorted(r["por_sym"].items()):
            print(f"     - {sym:7s}: Trades={cnt:4d} | WR={wrs:5.1f}% | PF={pfs:5.2f} | Suma={sums:+7.1f}R")
        print("-" * 112)

    print(f"[TIEMPO TOTAL SIMULACION 7 ACTIVOS EN RAM]: {(time.perf_counter() - t0):.2f} segundos")
