import sys
import time
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from xm_forex.indicators import perm_entropy

def cargar_m1_usdjpy() -> pd.DataFrame:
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
    return pd.concat(dfs, ignore_index=True).sort_values("date").drop_duplicates("date").set_index("date")

def _resumir_ohlc(df_m1: pd.DataFrame, regla: str) -> pd.DataFrame:
    return pd.DataFrame({
        "open":  df_m1["open"].resample(regla).first(),
        "high":  df_m1["high"].resample(regla).max(),
        "low":   df_m1["low"].resample(regla).min(),
        "close": df_m1["close"].resample(regla).last(),
    }).dropna().reset_index()

def _preparar_indicadores(df: pd.DataFrame, span_ewma: int = 60, pasos_cono_corto: int = 8, pasos_cono_largo: int = 32) -> pd.DataFrame:
    df = df.copy()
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
    df["radio_corto"] = cl * (np.exp(1.0 * df["sig_ewma"] * np.sqrt(pasos_cono_corto)) - 1.0)
    df["radio_largo"] = cl * (np.exp(1.0 * df["sig_ewma"] * np.sqrt(pasos_cono_largo)) - 1.0)
    return df

def extraer_senales_4_canales(df_m1: pd.DataFrame) -> dict[str, tuple[pd.DataFrame, list[dict]]]:
    """Construye los 4 canales exactos de USDJPY en v66.2: M5_APER, M15_NY, M30_CONT, H1_TEND."""
    pip_sz = 0.01
    canales_data = {}

    # 1. M15_NY (12..16 UTC, Lun-Jue)
    d1 = _resumir_ohlc(df_m1, "1D")
    tr1 = np.maximum(d1["high"] - d1["low"], np.maximum((d1["high"] - d1["close"].shift(1)).abs(), (d1["low"] - d1["close"].shift(1)).abs()))
    d1["ratio_d1"] = (tr1.rolling(14).mean() / tr1.rolling(60).mean().replace(0, np.nan)).shift(1).fillna(1.0)
    mapa_d1 = dict(zip(d1["date"].dt.normalize(), d1["ratio_d1"]))

    m15 = _preparar_indicadores(_resumir_ohlc(df_m1, "15min"), 60, 8, 32)
    m15["ent"] = perm_entropy(m15["close"], 30)
    delta = m15["close"].diff()
    m15["rsi14"] = 100.0 - (100.0 / (1.0 + delta.clip(lower=0).rolling(14).mean() / (-delta.clip(upper=0)).rolling(14).mean().replace(0, 1e-9)))
    sens_m15 = []
    for i in range(210, len(m15) - 45):
        dt = m15["date"].iloc[i]
        if not (0 <= dt.weekday() <= 3 and 12 <= dt.hour < 16) or mapa_d1.get(dt.normalize(), 1.0) < 0.60:
            continue
        atr14, atr60 = float(m15["atr14"].iloc[i]), float(m15["atr60"].iloc[i])
        if np.isnan(atr14) or (atr14 / pip_sz) < 10.0 or (atr14 / max(1e-9, atr60)) <= 1.18:
            continue
        ker, ent = float(m15["ker"].iloc[i]), float(m15["ent"].iloc[i])
        c_act, o_act = float(m15["close"].iloc[i]), float(m15["open"].iloc[i])
        if ent > 0.96 or ker < 0.26 or abs(c_act - o_act) / max(1e-9, atr14) > 0.85:
            continue
        ef, es, e200, snr = float(m15["ef"].iloc[i]), float(m15["es"].iloc[i]), float(m15["e200"].iloc[i]), float(m15["snr"].iloc[i])
        req_snr = max(0.98 if dt.weekday() == 0 else 0.0, (0.65 if ker >= 0.35 else 0.80) + 0.03)
        if abs(ef - es) < 0.15 * atr14 or snr < req_snr:
            continue
        sig = 1 if (ef > es and c_act > e200 and c_act > o_act) else (-1 if (ef < es and c_act < e200 and c_act < o_act) else 0)
        rsi = float(m15["rsi14"].iloc[i])
        if sig == 0 or (sig == 1 and rsi < 55.0) or (sig == -1 and rsi > 45.0):
            continue
        sens_m15.append({"idx": i, "date": dt, "sig": sig, "p0": c_act, "atr14": atr14, "rc": float(m15["radio_corto"].iloc[i]), "rl": float(m15["radio_largo"].iloc[i])})
    canales_data["M15_NY"] = (m15, sens_m15)

    # 2. Canales paralelos: M5_APER (12..14h, 5p), M30_CONT (13..17h, 15p), H1_TEND (7..17h, 20p)
    specs_par = [
        ("M5_APER",  "5min",  72, 12, 14,  5.0, 0.35, 0.90, 24, 96),
        ("M30_CONT", "30min", 48, 13, 17, 15.0, 0.35, 0.95,  4, 16),
        ("H1_TEND",  "1h",    24,  7, 17, 20.0, 0.35, 1.00,  2,  8),
    ]
    for cname, regla, m24, h_ini, h_fin, min_pips, ker_m, snr_m, p_c, p_l in specs_par:
        df_tf = _preparar_indicadores(_resumir_ohlc(df_m1, regla), 60, p_c, p_l)
        df_tf["max24"] = df_tf["high"].shift(1).rolling(m24).max()
        df_tf["min24"] = df_tf["low"].shift(1).rolling(m24).min()
        sens = []
        for i in range(210, len(df_tf) - 45):
            dt = df_tf["date"].iloc[i]
            if not (0 <= dt.weekday() <= 3 and h_ini <= dt.hour < h_fin):
                continue
            atr14, atr60 = float(df_tf["atr14"].iloc[i]), float(df_tf["atr60"].iloc[i])
            ker, snr = float(df_tf["ker"].iloc[i]), float(df_tf["snr"].iloc[i])
            if np.isnan(atr14) or (atr14 / pip_sz) < min_pips or (atr14 / max(1e-9, atr60)) <= 1.20 or ker < ker_m or snr < snr_m:
                continue
            c_ult, ef, es, e200 = float(df_tf["close"].iloc[i]), float(df_tf["ef"].iloc[i]), float(df_tf["es"].iloc[i]), float(df_tf["e200"].iloc[i])
            sig = 1 if (ef > es and c_ult > e200 and c_ult > float(df_tf["max24"].iloc[i])) else (-1 if (ef < es and c_ult < e200 and c_ult < float(df_tf["min24"].iloc[i])) else 0)
            if sig != 0:
                sens.append({"idx": i, "date": dt, "sig": sig, "p0": c_ult, "atr14": atr14, "rc": float(df_tf["radio_corto"].iloc[i]), "rl": float(df_tf["radio_largo"].iloc[i])})
        canales_data[cname] = (df_tf, sens)

    return canales_data

def simular_canal_v66(df_tf: pd.DataFrame, senales: list[dict], modo: str, max_velas: int = 40) -> pd.DataFrame:
    hi = df_tf["high"].values
    lo = df_tf["low"].values
    cl = df_tf["close"].values
    pip_sz = 0.01
    eventos = []
    cooldown = 0

    for s in senales:
        i = s["idx"]
        if i < cooldown or (i + max_velas) >= len(df_tf):
            continue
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
        pnl_r = -0.06
        pyr1 = pyr2 = pyr3 = False
        dur = max_velas

        for k in range(1, max_velas + 1):
            hk, lk, ck = float(hi[i + k]), float(lo[i + k]), float(cl[i + k])
            vivas = []
            for p_in, sl_p, peso in posiciones:
                if (sig == 1 and lk <= sl_p) or (sig == -1 and hk >= sl_p):
                    pnl_r += peso * (sig * (sl_p - p_in) / sl_d) - 0.04 * peso
                else:
                    vivas.append([p_in, sl_p, peso])
            posiciones = vivas
            if not posiciones:
                dur = k
                break

            if k >= 12:
                flot = sum(peso * (sig * (ck - p_in) / sl_d) for p_in, _, peso in posiciones)
                if flot < 0:
                    pnl_r += flot - 0.04 * sum(x[2] for x in posiciones)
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
            ck_f = float(cl[i + max_velas])
            pnl_r += sum(peso * (sig * (ck_f - p_in) / sl_d - 0.04) for p_in, _, peso in posiciones)

        eventos.append({"date": s["date"], "ym": str(s["date"].to_period("M")), "pnl_r": pnl_r})
        cooldown = i + max(4, dur // 2)

    return pd.DataFrame(eventos)

def ejecutar_validacion_completa() -> None:
    t0 = time.perf_counter()
    df_m1 = cargar_m1_usdjpy()
    canales = extraer_senales_4_canales(df_m1)

    print("=" * 102)
    print(" [PARTE 1] WALK-FORWARD MULTI-CANAL USDJPY (M5_APER + M15_NY + M30_CONT + H1_TEND | 2024-12 -> 2026-12)")
    print("=" * 102)

    for modo in ("V0_v66_Estatico", "V2_ModB_Hibrido_Acotado"):
        dfs_ev = []
        for cname, (df_tf, sens) in canales.items():
            ev_c = simular_canal_v66(df_tf, sens, modo)
            if len(ev_c) > 0:
                ev_c["canal"] = cname
                dfs_ev.append(ev_c)
        tot = pd.concat(dfs_ev, ignore_index=True).sort_values("date")
        r = tot["pnl_r"].values
        wins, losses = r[r > 0], r[r <= 0]
        pf = float(wins.sum() / abs(losses.sum())) if len(losses) > 0 else 99.0
        meses_pos = int((tot.groupby("ym")["pnl_r"].sum() > 0).sum())
        tot_meses = int(tot["ym"].nunique())
        print(f" {modo:26s} | Trades={len(r):4d} | WR={len(wins)/len(r)*100:5.1f}% | PF={pf:5.2f} | "
              f"Exp={np.mean(r):+6.3f}R | Suma={np.sum(r):+7.1f}R | MesesPos={meses_pos}/{tot_meses}")

    # Parte 2: Walk-Forward Mes a Mes en 55 anos (1971 -> 2026, 642 meses)
    csv_55 = ROOT / "estudio_probabilidad_grafica" / "usdjpy_1971_2026_daily.csv"
    if csv_55.exists():
        df_d = pd.read_csv(csv_55)
        df_d["date"] = pd.to_datetime(df_d["date"])
        df_d["open"] = df_d["price"]
        df_d["high"] = df_d["price"]
        df_d["low"] = df_d["price"]
        df_d["close"] = df_d["price"]
        df_d = _preparar_indicadores(df_d, span_ewma=30, pasos_cono_corto=5, pasos_cono_largo=20)

        sens_55 = []
        for i in range(65, len(df_d) - 25):
            atr14 = float(df_d["atr14"].iloc[i])
            c_act = float(df_d["close"].iloc[i])
            ef, es, e200 = float(df_d["ef"].iloc[i]), float(df_d["es"].iloc[i]), float(df_d["e200"].iloc[i])
            if np.isnan(atr14) or atr14 <= 0:
                continue
            sig = 1 if (ef > es and c_act > e200) else (-1 if (ef < es and c_act < e200) else 0)
            if sig != 0:
                sens_55.append({"idx": i, "date": df_d["date"].iloc[i], "sig": sig, "p0": c_act, "atr14": atr14,
                                "rc": float(df_d["radio_corto"].iloc[i]), "rl": float(df_d["radio_largo"].iloc[i])})

        print("\n" + "=" * 102)
        print(f" [PARTE 2] WALK-FORWARD HISTORICO 55 ANOS (1971 -> 2026) | Senales evaluadas: {len(sens_55)}")
        print("=" * 102)
        for modo in ("V0_v66_Estatico", "V2_ModB_Hibrido_Acotado"):
            ev_55 = simular_canal_v66(df_d, sens_55, modo, max_velas=20)
            r = ev_55["pnl_r"].values
            wins, losses = r[r > 0], r[r <= 0]
            pf = float(wins.sum() / abs(losses.sum())) if len(losses) > 0 else 99.0
            print(f" {modo:26s} | Trades={len(r):4d} | WR={len(wins)/len(r)*100:5.1f}% | PF={pf:5.2f} | "
                  f"Exp={np.mean(r):+6.3f}R | Suma={np.sum(r):+7.1f}R")
    print("=" * 102)
    print(f"[TIEMPO TOTAL EN RAM]: {(time.perf_counter() - t0):.2f} segundos")

if __name__ == "__main__":
    ejecutar_validacion_completa()
