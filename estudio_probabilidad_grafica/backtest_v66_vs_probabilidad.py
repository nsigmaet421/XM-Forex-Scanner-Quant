import time
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent

def cargar_usdjpy_m15_ohlc() -> pd.DataFrame:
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
    ohlc = pd.DataFrame({
        "open": df_m1["open"].resample("15min").first(),
        "high": df_m1["high"].resample("15min").max(),
        "low":  df_m1["low"].resample("15min").min(),
        "close": df_m1["close"].resample("15min").last(),
    }).dropna().reset_index()
    return ohlc

def simular_senales_y_filtros(df: pd.DataFrame) -> pd.DataFrame:
    """Evalua señales v66.2 sobre USDJPY M15 y calcula en cada señal la probabilidad Modulo B."""
    df = df.copy()
    c = df["close"].values
    h = df["high"].values
    l = df["low"].values

    # Indicadores base v66.2 (EMA21, EMA55, ATR14, KER10)
    df["ema21"] = df["close"].ewm(span=21, adjust=False).mean()
    df["ema55"] = df["close"].ewm(span=55, adjust=False).mean()
    tr = np.maximum(h - l, np.maximum(np.abs(h - np.roll(c, 1)), np.abs(l - np.roll(c, 1))))
    tr[0] = h[0] - l[0]
    df["atr14"] = pd.Series(tr).rolling(14).mean()

    cambio_neto = np.abs(df["close"] - df["close"].shift(10))
    suma_pasos = df["close"].diff().abs().rolling(10).sum()
    df["ker10"] = (cambio_neto / suma_pasos.replace(0, np.nan)).fillna(0.0)

    # Volatilidad EWMA del Modulo B (span=60) y z*_4h de ruptura de regimen
    df["r"] = np.log(df["close"] / df["close"].shift(1))
    df["sig_ewma"] = df["r"].ewm(span=60, adjust=False).std(bias=False)
    ret_4h = np.log(df["close"] / df["close"].shift(16))
    df["z_4h"] = (ret_4h / (df["sig_ewma"] * np.sqrt(16.0)).replace(0, np.nan)).fillna(0.0)

    # Precalcular innovaciones estandarizadas para First-Passage vectorizado rapido
    z_innov_all = (df["r"] / df["sig_ewma"].replace(0, np.nan)).values
    rng = np.random.default_rng(42)

    eventos = []
    n = len(df)
    cooldown_hasta = 0

    for i in range(400, n - 96):
        if i < cooldown_hasta:
            continue

        # Filtro dias Pareto (Mar=1, Mie=2, Jue=3, Vie=4) y sesion activa
        dow = df["date"].iloc[i].dayofweek
        if dow not in (1, 2, 3, 4):
            continue

        atr = float(df["atr14"].iloc[i])
        sig_act = float(df["sig_ewma"].iloc[i])
        ker = float(df["ker10"].iloc[i])
        if np.isnan(atr) or atr <= 0 or np.isnan(sig_act) or sig_act <= 0 or ker < 0.25:
            continue

        e21 = float(df["ema21"].iloc[i])
        e55 = float(df["ema55"].iloc[i])
        e21_prev = float(df["ema21"].iloc[i - 1])
        p0 = float(c[i])

        direccion = None
        if e21 > e55 and p0 > e21 and c[i - 1] <= e21_prev:
            direccion = "BUY"
        elif e21 < e55 and p0 < e21 and c[i - 1] >= e21_prev:
            direccion = "SELL"

        if not direccion:
            continue

        # Calcular probabilidad First-Passage (3,000 trayectorias bootstrap causal hasta i)
        z_pool = z_innov_all[max(60, i - 3000) : i]
        z_pool = z_pool[~np.isnan(z_pool)]
        shocks = rng.choice(z_pool, size=(3000, 96), replace=True) * sig_act
        paths = p0 * np.exp(np.cumsum(shocks, axis=1))

        sl_dist = 1.5 * atr
        signo = 1.0 if direccion == "BUY" else -1.0
        sl_px = p0 - signo * sl_dist
        tp1_px = p0 + signo * (1.35 * sl_dist)
        tp2_px = p0 + signo * (2.75 * sl_dist)
        tp3_px = p0 + signo * (4.00 * sl_dist)

        if signo > 0:
            hit_sl = paths <= sl_px
            hit_tp1 = paths >= tp1_px
            hit_tp2 = paths >= tp2_px
        else:
            hit_sl = paths >= sl_px
            hit_tp1 = paths <= tp1_px
            hit_tp2 = paths <= tp2_px

        idx_sl = np.where(hit_sl.any(axis=1), hit_sl.argmax(axis=1), 999)
        idx_t1 = np.where(hit_tp1.any(axis=1), hit_tp1.argmax(axis=1), 999)
        idx_t2 = np.where(hit_tp2.any(axis=1), hit_tp2.argmax(axis=1), 999)

        p_tp1 = float(np.mean((idx_t1 < 999) & (idx_t1 < idx_sl))) * 100.0
        p_tp2 = float(np.mean((idx_t2 < 999) & (idx_t2 < idx_sl))) * 100.0
        z_reg = float(df["z_4h"].iloc[i])

        # Simular resultado real en las siguientes 96 velas (24h) con gestion v66.2 (BE tras +1.35R + friccion 0.08R)
        pnl_r = -0.08  # friccion base (spread + slippage)
        be_activo = False
        toco_t1 = False
        toco_t2 = False
        velas_dur = 96

        for k in range(1, 97):
            hi_k = float(h[i + k])
            lo_k = float(l[i + k])
            sl_actual = (p0 + signo * 0.05 * sl_dist) if be_activo else sl_px

            if (signo > 0 and lo_k <= sl_actual) or (signo < 0 and hi_k >= sl_actual):
                pnl_r += (0.05 if be_activo else -1.0)
                velas_dur = k
                break

            if not toco_t1 and ((signo > 0 and hi_k >= tp1_px) or (signo < 0 and lo_k <= tp1_px)):
                toco_t1 = True
                be_activo = True
                pnl_r += 0.40 * 1.35  # cierre parcial 40% en PYR1

            if not toco_t2 and ((signo > 0 and hi_k >= tp2_px) or (signo < 0 and lo_k <= tp2_px)):
                toco_t2 = True
                pnl_r += 0.35 * 2.75  # cierre parcial 35% en PYR2

            if (signo > 0 and hi_k >= tp3_px) or (signo < 0 and lo_k <= tp3_px):
                pnl_r += 0.25 * 4.00  # cierre final 25% en PYR3
                velas_dur = k
                break
        else:
            # Cierre por tiempo a las 24h
            rem = 0.25 if toco_t2 else (0.60 if toco_t1 else 1.0)
            ret_fin = signo * (float(c[i + 96]) - p0) / sl_dist
            pnl_r += rem * ret_fin

        eventos.append({
            "date": df["date"].iloc[i],
            "dir": direccion,
            "z_4h": z_reg,
            "ruptura": abs(z_reg) > 1.96,
            "p_tp1": p_tp1,
            "p_tp2": p_tp2,
            "pnl_r": pnl_r,
            "dur": velas_dur,
        })
        cooldown_hasta = i + max(4, velas_dur // 2)

    return pd.DataFrame(eventos)

def evaluar_escenarios(ev: pd.DataFrame) -> None:
    escenarios = {
        "S0_v66_Baseline (Sin filtro)": ev,
        "S1_Filtro_Regimen (|z4h|<=1.96)": ev[~ev["ruptura"]],
        "S2_Filtro_Prob_Media (P1>=48%)": ev[(~ev["ruptura"]) & (ev["p_tp1"] >= 48.0)],
        "S3_Filtro_Prob_Alta (P1>=50% & P2>=30%)": ev[(~ev["ruptura"]) & (ev["p_tp1"] >= 50.0) & (ev["p_tp2"] >= 30.0)],
    }

    print("=" * 106)
    print(" BACKTEST EN RAM: v66.2 BASE vs. v66.2 + HERRAMIENTA PROBABILIDAD MODULO B (USDJPY M15 2024-2026)")
    print("=" * 106)
    print(" Escenario                               | Trades | WinRate | ProfitFactor | Expectancy | MaxDD_R | Suma_R")
    print("-" * 106)

    for nom, sub in escenarios.items():
        if len(sub) == 0:
            continue
        r = sub["pnl_r"].values
        wins = r[r > 0]
        losses = r[r <= 0]
        wr = len(wins) / len(r) * 100.0
        pf = float(wins.sum() / abs(losses.sum())) if len(losses) > 0 and abs(losses.sum()) > 0 else 99.0
        exp_r = float(np.mean(r))
        eq = np.cumsum(r)
        dd_r = float(np.max(np.maximum.accumulate(eq) - eq))
        print(f" {nom:39s} | {len(r):6d} | {wr:6.1f}% | {pf:12.2f} | {exp_r:+9.3f}R | {dd_r:6.2f}R | {eq[-1]:+7.2f}R")
    print("=" * 106)

if __name__ == "__main__":
    t0 = time.perf_counter()
    ohlc = cargar_usdjpy_m15_ohlc()
    print(f"[OK] Cargadas {len(ohlc):,} velas M15 reales de USDJPY ({ohlc['date'].iloc[0]} -> {ohlc['date'].iloc[-1]})")
    ev = simular_senales_y_filtros(ohlc)
    evaluar_escenarios(ev)
    print(f"[TIEMPO TOTAL BACKTEST EN RAM]: {(time.perf_counter() - t0):.2f} segundos")
