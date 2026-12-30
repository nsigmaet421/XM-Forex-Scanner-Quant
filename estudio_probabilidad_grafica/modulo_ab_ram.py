import sqlite3
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parent.parent

def buscar_series_reales() -> dict[str, pd.DataFrame]:
    """Localiza series reales disponibles en el proyecto (x time.xlsx, CSVs, Parquet o SQLite)."""
    series: dict[str, pd.DataFrame] = {}

    for p in ROOT.rglob("x time.xlsx"):
        df = pd.read_excel(p)
        df.columns = ["date", "price"] + list(df.columns[2:])
        df = df[["date", "price"]].dropna(subset=["price"])
        df["date"] = pd.to_datetime(df["date"])
        df = df.sort_values("date").drop_duplicates("date").reset_index(drop=True)
        series["USDJPY_XTIME_DAILY"] = df

    for ext in ("*.csv", "*.parquet"):
        for p in ROOT.rglob(ext):
            if any(x in p.parts for x in (".git", "__pycache__", "archive_legacy", "backups")):
                continue
            if not any(k in p.name.upper() for k in ("USDJPY", "GOLD", "XAUUSD", "EURJPY", "GBPJPY", "SILVER")):
                continue
            try:
                df = pd.read_csv(p) if p.suffix.lower() == ".csv" else pd.read_parquet(p)
                cols_low = {c.lower(): c for c in df.columns}
                col_t = next((cols_low[k] for k in ("time", "date", "datetime", "timestamp") if k in cols_low), None)
                col_p = next((cols_low[k] for k in ("close", "price", "x", "bid") if k in cols_low), None)
                if col_t and col_p and len(df) >= 200:
                    sub = df[[col_t, col_p]].rename(columns={col_t: "date", col_p: "price"}).dropna()
                    sub["price"] = pd.to_numeric(sub["price"], errors="coerce")
                    sub = sub[sub["price"] > 0].dropna()
                    if pd.api.types.is_numeric_dtype(sub["date"]):
                        u = "ms" if sub["date"].iloc[0] > 1e11 else "s"
                        sub["date"] = pd.to_datetime(sub["date"], unit=u)
                    else:
                        sub["date"] = pd.to_datetime(sub["date"])
                    sub = sub.sort_values("date").drop_duplicates("date").reset_index(drop=True)
                    if len(sub) >= 200:
                        series[p.stem.upper()] = sub
            except Exception:
                continue

    for db_p in ROOT.rglob("*.db"):
        if "archive_legacy" in db_p.parts or "backups" in db_p.parts:
            continue
        try:
            con = sqlite3.connect(db_p)
            tablas = [r[0] for r in con.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()]
            for t in tablas:
                cols = [r[1] for r in con.execute(f"PRAGMA table_info({t})").fetchall()]
                cols_low = {c.lower(): c for c in cols}
                col_t = next((cols_low[k] for k in ("time", "date", "timestamp") if k in cols_low), None)
                col_p = next((cols_low[k] for k in ("close", "price", "bid") if k in cols_low), None)
                col_s = next((cols_low[k] for k in ("symbol", "pair", "activo") if k in cols_low), None)
                if col_t and col_p and col_s:
                    q = f"SELECT {col_s} as sym, {col_t} as date, {col_p} as price FROM {t}"
                    df_db = pd.read_sql_query(q, con)
                    for sym, grp in df_db.groupby("sym"):
                        sub = grp[["date", "price"]].dropna()
                        sub["price"] = pd.to_numeric(sub["price"], errors="coerce")
                        sub = sub[sub["price"] > 0].dropna()
                        if pd.api.types.is_numeric_dtype(sub["date"]):
                            sub["date"] = pd.to_datetime(sub["date"], unit="s")
                        else:
                            sub["date"] = pd.to_datetime(sub["date"])
                        sub = sub.sort_values("date").drop_duplicates("date").reset_index(drop=True)
                        if len(sub) >= 200:
                            series[f"DB_{sym}"] = sub
            con.close()
        except Exception:
            continue

    return series

def tests_supuestos(r: np.ndarray) -> dict:
    """Parte VII: Tests obligatorios de estacionariedad, colas y autocorrelacion."""
    n = len(r)
    curt = float(stats.kurtosis(r, fisher=False))
    asim = float(stats.skew(r))
    _, jb_p = stats.jarque_bera(r)
    ac_r1 = float(pd.Series(r).autocorr(lag=1)) if n > 5 else 0.0
    ac_r2_1 = float(pd.Series(r ** 2).autocorr(lag=1)) if n > 5 else 0.0
    sd = float(np.std(r, ddof=1))
    colas_3s = int(np.sum(np.abs(r - np.mean(r)) > 3.0 * sd))
    return {
        "n": n,
        "curtosis": round(curt, 2),
        "asimetria": round(asim, 3),
        "jb_p": round(float(jb_p), 5),
        "autocorr_r1": round(ac_r1, 4),
        "autocorr_r2_1": round(ac_r2_1, 4),
        "colas_3sigma": colas_3s,
    }

def modulo_b_regimenes(df: pd.DataFrame, ventana_vol: int = 60) -> dict:
    """Parte VIII: Serie sigma movil -> picos (>2x mediana) -> duraciones -> razones q."""
    r = np.log(df["price"] / df["price"].shift(1)).dropna()
    dates = df["date"].iloc[1:].reset_index(drop=True)
    sig_movil = r.rolling(ventana_vol).std(ddof=1).dropna()
    dates_sig = df['date'].loc[sig_movil.index].reset_index(drop=True)
    sig_vals = sig_movil.values

    mediana_sig = float(np.median(sig_vals))
    umbral_pico = 2.0 * mediana_sig
    en_pico = sig_vals > umbral_pico

    indices_picos = []
    ultimo_idx = -ventana_vol * 2
    for i, flag in enumerate(en_pico):
        if flag and (i - ultimo_idx) >= ventana_vol:
            indices_picos.append(i)
            ultimo_idx = i

    fechas_picos = [dates_sig.iloc[i] for i in indices_picos]
    duraciones = np.diff(indices_picos).tolist() if len(indices_picos) >= 2 else []
    razones_q = [round(duraciones[i + 1] / duraciones[i], 3) for i in range(len(duraciones) - 1)] if len(duraciones) >= 2 else []

    fecha_ultimo_pico = fechas_picos[-1] if fechas_picos else df["date"].iloc[0]
    return {
        "mediana_sigma": mediana_sig,
        "umbral_pico": umbral_pico,
        "num_picos": len(indices_picos),
        "fechas_picos": [str(d.date()) for d in fechas_picos],
        "duraciones_obs": duraciones,
        "razones_q": razones_q,
        "fecha_ultimo_pico": fecha_ultimo_pico,
    }

def evaluar_walk_forward(nombre: str, df: pd.DataFrame) -> None:
    print("=" * 98)
    print(f" SERIE: {nombre} | Observaciones: {len(df):,} | Rango: {df['date'].iloc[0]} -> {df['date'].iloc[-1]}")
    print("=" * 98)

    dt_dias = df["date"].diff().dropna().dt.total_seconds().median() / 86400.0
    factor_anual = 252.0 if dt_dias >= 0.8 else round(252.0 / max(dt_dias, 1e-5), 2)
    print(f" Paso temporal mediano: {dt_dias:.4f} dias | Factor anualizacion: {factor_anual}")

    r_all = np.log(df["price"] / df["price"].shift(1)).dropna().values
    sup = tests_supuestos(r_all)
    print(f" [SUPUESTOS] Curtosis={sup['curtosis']} (ref 3.0) | Asimetria={sup['asimetria']} | "
          f"JB_p={sup['jb_p']} | AC(r)={sup['autocorr_r1']} | AC(r^2)={sup['autocorr_r2_1']} | "
          f"|r|>3s={sup['colas_3sigma']}/{sup['n']}")

    mod_b = modulo_b_regimenes(df, ventana_vol=60)
    print(f" [MODULO B]  Picos detectados={mod_b['num_picos']} | Ultimo pico={str(mod_b['fecha_ultimo_pico'])[:10]} | "
          f"Duraciones(obs)={mod_b['duraciones_obs'][-6:]} | Razones q={mod_b['razones_q'][-5:]}")

    n = len(df)
    paso_horizonte = max(20, int(n * 0.04))
    cortes_idx = np.linspace(int(n * 0.60), n - paso_horizonte - 1, 8, dtype=int)

    aciertos_base = {68: 0, 95: 0, 99: 0}
    aciertos_mod_b = {68: 0, 95: 0, 99: 0}
    total = 0

    print("\n Corte        | P0       | Real     | ModA(mu_a / sig_a) | z*_A  | ModB(mu_a / sig_a) | z*_B  | Cob95 A/B")
    print("-" * 105)

    for idx_c in cortes_idx:
        df_tr = df.iloc[: idx_c + 1]
        df_te = df.iloc[idx_c + 1 : idx_c + 1 + paso_horizonte]
        if len(df_te) < paso_horizonte:
            continue

        P0 = float(df_tr["price"].iloc[-1])
        real = float(df_te["price"].iloc[-1])
        T = paso_horizonte / factor_anual

        r_tr = np.log(df_tr["price"] / df_tr["price"].shift(1)).dropna().values
        mu_a = float(np.mean(r_tr) * factor_anual)
        sig_a = float(np.std(r_tr, ddof=1) * np.sqrt(factor_anual))
        drift_a = (mu_a - 0.5 * sig_a ** 2) * T
        vol_a = sig_a * np.sqrt(T)
        z_a = (np.log(real / P0) - drift_a) / max(vol_a, 1e-12)

        mb_tr = modulo_b_regimenes(df_tr, ventana_vol=60)
        df_post = df_tr[df_tr["date"] >= mb_tr["fecha_ultimo_pico"]]
        if len(df_post) < 60:
            df_post = df_tr.iloc[-max(120, len(df_tr) // 4) :]
        r_b = np.log(df_post["price"] / df_post["price"].shift(1)).dropna().values
        mu_b = float(np.mean(r_b) * factor_anual)
        sig_b = float(np.std(r_b, ddof=1) * np.sqrt(factor_anual))
        drift_b = (mu_b - 0.5 * sig_b ** 2) * T
        vol_b = sig_b * np.sqrt(T)
        z_b = (np.log(real / P0) - drift_b) / max(vol_b, 1e-12)

        total += 1
        for niv, z_crit in [(68, 1.0), (95, 1.96), (99, 2.576)]:
            if abs(z_a) <= z_crit:
                aciertos_base[niv] += 1
            if abs(z_b) <= z_crit:
                aciertos_mod_b[niv] += 1

        ok_a = "OK" if abs(z_a) <= 1.96 else "RUPT"
        ok_b = "OK" if abs(z_b) <= 1.96 else "RUPT"
        f_str = str(df_tr["date"].iloc[-1])[:10]
        print(f" {f_str} | {P0:8.2f} | {real:8.2f} | {mu_a*100:+6.2f}% / {sig_a*100:5.2f}% | {z_a:+5.2f} | "
              f"{mu_b*100:+6.2f}% / {sig_b*100:5.2f}% | {z_b:+5.2f} | {ok_a:4s}/{ok_b:4s}")

    if total > 0:
        print("-" * 105)
        print(f" COBERTURA WALK-FORWARD (N={total} cortes, horizonte={paso_horizonte} velas):")
        print(f"   Modulo A (Expansivo): 68%={aciertos_base[68]}/{total} ({aciertos_base[68]/total*100:.1f}%) | "
              f"95%={aciertos_base[95]}/{total} ({aciertos_base[95]/total*100:.1f}%) | "
              f"99%={aciertos_base[99]}/{total} ({aciertos_base[99]/total*100:.1f}%)")
        print(f"   Modulo A+B (Regimen): 68%={aciertos_mod_b[68]}/{total} ({aciertos_mod_b[68]/total*100:.1f}%) | "
              f"95%={aciertos_mod_b[95]}/{total} ({aciertos_mod_b[95]/total*100:.1f}%) | "
              f"99%={aciertos_mod_b[99]}/{total} ({aciertos_mod_b[99]/total*100:.1f}%)\n")

if __name__ == "__main__":
    series = buscar_series_reales()
    if not series:
        print("[AVISO] No se encontraron archivos historicos de precios en el repo.")
    else:
        print(f"[OK] Series reales localizadas en RAM: {list(series.keys())}\n")
        dfs_usdjpy = [df for k, df in series.items() if "USDJPY" in k]
        if len(dfs_usdjpy) >= 2:
            df_full = pd.concat(dfs_usdjpy, ignore_index=True).sort_values("date").drop_duplicates("date").reset_index(drop=True)
            for tf, regla in [("DAILY_1D", "1D"), ("HORARIO_1H", "1h"), ("INTRADIA_M15", "15min")]:
                df_tf = df_full.set_index("date")["price"].resample(regla).last().dropna().reset_index()
                evaluar_walk_forward(f"USDJPY_COMPLETO_{tf}", df_tf)
        else:
            for nom, df_s in list(series.items())[:5]:
                evaluar_walk_forward(nom, df_s)
