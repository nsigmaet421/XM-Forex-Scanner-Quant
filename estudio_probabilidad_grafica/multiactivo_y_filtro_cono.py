import time
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parent.parent

def buscar_todos_los_activos() -> dict[str, pd.DataFrame]:
    por_sym: dict[str, list[pd.DataFrame]] = {}
    claves = ("USDJPY", "GOLD", "XAUUSD", "SILVER", "XAGUSD", "EURJPY", "GBPJPY", "CHFJPY", "CADJPY", "EURUSD", "GBPUSD")

    for base in (ROOT, Path(r"C:\Users\net42\Desktop"), Path(r"C:\Users\net42\Downloads")):
        if not base.exists():
            continue
        for p in base.rglob("*"):
            if not p.is_file() or p.suffix.lower() not in (".csv", ".parquet", ".xlsx"):
                continue
            if any(x in p.parts for x in (".git", "__pycache__", "archive_legacy", "backups", "estudio_probabilidad_grafica")):
                continue
            sym = next((k for k in claves if k in p.name.upper()), None)
            if not sym:
                continue
            try:
                if p.suffix.lower() == ".csv":
                    df = pd.read_csv(p)
                elif p.suffix.lower() == ".parquet":
                    df = pd.read_parquet(p)
                else:
                    df = pd.read_excel(p)
                cols_low = {c.lower(): c for c in df.columns}
                col_t = next((cols_low[k] for k in ("time", "date", "datetime", "timestamp") if k in cols_low), None)
                col_c = next((cols_low[k] for k in ("close", "price", "x", "bid") if k in cols_low), None)
                if col_t and col_c and len(df) >= 200:
                    sub = pd.DataFrame()
                    sub["date"] = df[col_t]
                    sub["close"] = pd.to_numeric(df[col_c], errors="coerce")
                    sub["high"] = pd.to_numeric(df[cols_low["high"]], errors="coerce") if "high" in cols_low else sub["close"]
                    sub["low"] = pd.to_numeric(df[cols_low["low"]], errors="coerce") if "low" in cols_low else sub["close"]
                    sub = sub[sub["close"] > 0].dropna()
                    if pd.api.types.is_numeric_dtype(sub["date"]):
                        u = "ms" if sub["date"].iloc[0] > 1e11 else "s"
                        sub["date"] = pd.to_datetime(sub["date"], unit=u)
                    else:
                        sub["date"] = pd.to_datetime(sub["date"])
                    por_sym.setdefault(sym, []).append(sub)
            except Exception:
                continue

    resultado = {}
    for sym, lista in por_sym.items():
        df_cat = pd.concat(lista, ignore_index=True).sort_values("date").drop_duplicates("date").set_index("date")
        ohlc_m15 = pd.DataFrame({
            "high": df_cat["high"].resample("15min").max(),
            "low":  df_cat["low"].resample("15min").min(),
            "close": df_cat["close"].resample("15min").last(),
        }).dropna().reset_index()
        if len(ohlc_m15) >= 500:
            resultado[sym] = ohlc_m15
    return resultado

def diagnostico_multiactivo(activos: dict[str, pd.DataFrame]) -> None:
    print("=" * 102)
    print(" [PARTE 1] RADIODIANOSTICO MULTI-ACTIVO EN RAM (M15 — VOLATILIDAD EWMA, CURTOSIS Y COBERTURA)")
    print("=" * 102)
    print(" Activo   | Velas M15 | Curtosis | Sig_EWMA_M15 | Banda95_8h(%) | Cob95_EWMA | Cob95_Empirica")
    print("-" * 102)

    for sym, df in activos.items():
        r = np.log(df["close"] / df["close"].shift(1)).dropna()
        sig_ew = r.ewm(span=60, adjust=False).std(bias=False)
        curt = float(stats.kurtosis(r.values, fisher=False))
        sig_act = float(sig_ew.iloc[-1])

        # Validar cobertura en 100 cortes a H=32 velas (8h)
        acc_r = r.rolling(32).sum().values
        sig_base = np.roll(sig_ew.values, 32)
        valid = (~np.isnan(acc_r)) & (np.arange(len(acc_r)) >= 92)
        z_emp = acc_r[valid] / np.maximum(sig_base[valid] * np.sqrt(32.0), 1e-12)

        cob_ewma = float(np.mean(np.abs(z_emp) <= 1.96)) * 100.0
        ql95, qh95 = np.nanquantile(z_emp, [0.025, 0.975])
        cob_emp = float(np.mean((z_emp >= ql95) & (z_emp <= qh95))) * 100.0
        ancho_95 = 2 * 1.96 * sig_act * np.sqrt(32.0) * 100.0

        print(f" {sym:8s} | {len(df):9,d} | {curt:8.2f} | {sig_act*100:10.4f}% | {ancho_95:11.2f}% | {cob_ewma:8.1f}% | {cob_emp:12.1f}%")
    print("=" * 102 + "\n")

def probar_filtro_cono_correcto(df: pd.DataFrame) -> None:
    """Prueba los filtros correctos del cono: No-Agotamiento (|z4h|<=1.25) y Alcance Realista (TP1 dentro del cono 68%)."""
    df = df.copy()
    c = df["close"].values
    h = df["high"].values
    l = df["low"].values

    df["ema21"] = df["close"].ewm(span=21, adjust=False).mean()
    df["ema55"] = df["close"].ewm(span=55, adjust=False).mean()
    tr = np.maximum(h - l, np.maximum(np.abs(h - np.roll(c, 1)), np.abs(l - np.roll(c, 1))))
    tr[0] = h[0] - l[0]
    df["atr14"] = pd.Series(tr).rolling(14).mean()

    cambio_neto = np.abs(df["close"] - df["close"].shift(10))
    suma_pasos = df["close"].diff().abs().rolling(10).sum()
    df["ker10"] = (cambio_neto / suma_pasos.replace(0, np.nan)).fillna(0.0)

    df["r"] = np.log(df["close"] / df["close"].shift(1))
    df["sig_ewma"] = df["r"].ewm(span=60, adjust=False).std(bias=False)
    ret_4h = np.log(df["close"] / df["close"].shift(16))
    df["z_4h"] = (ret_4h / (df["sig_ewma"] * np.sqrt(16.0)).replace(0, np.nan)).fillna(0.0)

    eventos = []
    cooldown_hasta = 0
    for i in range(400, len(df) - 96):
        if i < cooldown_hasta or df["date"].iloc[i].dayofweek not in (1, 2, 3, 4):
            continue
        atr = float(df["atr14"].iloc[i])
        sig_act = float(df["sig_ewma"].iloc[i])
        ker = float(df["ker10"].iloc[i])
        if np.isnan(atr) or atr <= 0 or np.isnan(sig_act) or sig_act <= 0 or ker < 0.25:
            continue

        e21, e55, e21_prev, p0 = float(df["ema21"].iloc[i]), float(df["ema55"].iloc[i]), float(df["ema21"].iloc[i - 1]), float(c[i])
        direccion = "BUY" if (e21 > e55 and p0 > e21 and c[i - 1] <= e21_prev) else ("SELL" if (e21 < e55 and p0 < e21 and c[i - 1] >= e21_prev) else None)
        if not direccion:
            continue

        sl_dist = 1.5 * atr
        signo = 1.0 if direccion == "BUY" else -1.0
        sl_px = p0 - signo * sl_dist
        tp1_px = p0 + signo * (1.35 * sl_dist)
        tp2_px = p0 + signo * (2.75 * sl_dist)
        tp3_px = p0 + signo * (4.00 * sl_dist)

        # Radio del cono 68% a 8h (32 velas M15) en precio
        radio_cono_68 = p0 * (np.exp(1.0 * sig_act * np.sqrt(32.0)) - 1.0)
        tp1_cabe_en_cono68 = (1.35 * sl_dist) <= radio_cono_68
        z_4h_favor = signo * float(df["z_4h"].iloc[i])  # positivo = ya subio/bajo mucho antes de entrar

        pnl_r = -0.08
        be_activo = toco_t1 = toco_t2 = False
        velas_dur = 96
        for k in range(1, 97):
            hi_k, lo_k = float(h[i + k]), float(l[i + k])
            sl_act = (p0 + signo * 0.05 * sl_dist) if be_activo else sl_px
            if (signo > 0 and lo_k <= sl_act) or (signo < 0 and hi_k >= sl_act):
                pnl_r += (0.05 if be_activo else -1.0)
                velas_dur = k
                break
            if not toco_t1 and ((signo > 0 and hi_k >= tp1_px) or (signo < 0 and lo_k <= tp1_px)):
                toco_t1 = be_activo = True
                pnl_r += 0.40 * 1.35
            if not toco_t2 and ((signo > 0 and hi_k >= tp2_px) or (signo < 0 and lo_k <= tp2_px)):
                toco_t2 = True
                pnl_r += 0.35 * 2.75
            if (signo > 0 and hi_k >= tp3_px) or (signo < 0 and lo_k <= tp3_px):
                pnl_r += 0.25 * 4.00
                velas_dur = k
                break
        else:
            rem = 0.25 if toco_t2 else (0.60 if toco_t1 else 1.0)
            pnl_r += rem * (signo * (float(c[i + 96]) - p0) / sl_dist)

        eventos.append({
            "z_4h_favor": z_4h_favor,
            "cabe_cono68": tp1_cabe_en_cono68,
            "pnl_r": pnl_r,
        })
        cooldown_hasta = i + max(4, velas_dur // 2)

    ev = pd.DataFrame(eventos)
    filtros = {
        "F0_Baseline_Sin_Filtro": ev,
        "F1_No_Agotado (z_4h_favor <= 1.0)": ev[ev["z_4h_favor"] <= 1.0],
        "F2_TP1_Cabe_En_Cono_68%": ev[ev["cabe_cono68"]],
        "F3_Combo (No_Agotado + Cabe_Cono68)": ev[(ev["z_4h_favor"] <= 1.0) & (ev["cabe_cono68"])],
    }

    print("=" * 102)
    print(" [PARTE 2] PRUEBA DE FILTROS DE CONO CORRECTOS (NO-AGOTAMIENTO + ALCANCE REALISTA EN CONO 68%)")
    print("=" * 102)
    print(" Escenario                            | Trades | WinRate | ProfitFactor | Expectancy | MaxDD_R | Suma_R")
    print("-" * 102)
    for nom, sub in filtros.items():
        if len(sub) == 0:
            continue
        r = sub["pnl_r"].values
        wins, losses = r[r > 0], r[r <= 0]
        wr = len(wins) / len(r) * 100.0
        pf = float(wins.sum() / abs(losses.sum())) if len(losses) > 0 and abs(losses.sum()) > 0 else 99.0
        eq = np.cumsum(r)
        dd = float(np.max(np.maximum.accumulate(eq) - eq))
        print(f" {nom:36s} | {len(r):6d} | {wr:6.1f}% | {pf:12.2f} | {np.mean(r):+9.3f}R | {dd:6.2f}R | {eq[-1]:+7.2f}R")
    print("=" * 102)

if __name__ == "__main__":
    activos = buscar_todos_los_activos()
    diagnostico_multiactivo(activos)
    if "USDJPY" in activos:
        probar_filtro_cono_correcto(activos["USDJPY"])
