import time
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parent.parent
BUSCAR_DIRS = [ROOT, Path(r"C:\Users\net42\Desktop"), Path(r"C:\Users\net42\Downloads")]

def localizar_todas_las_series() -> dict[str, pd.DataFrame]:
    series: dict[str, pd.DataFrame] = {}

    # 1. Buscar x time.xlsx (serie historica desde 1971)
    for base in BUSCAR_DIRS:
        if not base.exists():
            continue
        for p in base.rglob("x time.xlsx"):
            if "archive_legacy" in p.parts:
                continue
            try:
                df = pd.read_excel(p)
                df.columns = ["date", "price"] + list(df.columns[2:])
                df = df[["date", "price"]].dropna()
                df["price"] = pd.to_numeric(df["price"], errors="coerce")
                df = df[df["price"] > 0].dropna()
                df["date"] = pd.to_datetime(df["date"])
                df = df.sort_values("date").drop_duplicates("date").reset_index(drop=True)
                if len(df) >= 200:
                    series["USDJPY_1971_DAILY"] = df
                    break
            except Exception:
                continue
        if "USDJPY_1971_DAILY" in series:
            break

    # 2. Buscar series CSV / Parquet del repositorio y concatenar por simbolo
    por_simbolo: dict[str, list[pd.DataFrame]] = {}
    for p in ROOT.rglob("*"):
        if not p.is_file() or p.suffix.lower() not in (".csv", ".parquet"):
            continue
        if any(x in p.parts for x in (".git", "__pycache__", "archive_legacy", "backups")):
            continue
        sym = next((k for k in ("USDJPY", "GOLD", "XAUUSD", "EURJPY", "GBPJPY", "CHFJPY", "CADJPY", "SILVER") if k in p.name.upper()), None)
        if not sym:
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
                por_simbolo.setdefault(sym, []).append(sub)
        except Exception:
            continue

    for sym, lista in por_simbolo.items():
        df_cat = pd.concat(lista, ignore_index=True).sort_values("date").drop_duplicates("date").reset_index(drop=True)
        df_daily = df_cat.set_index("date")["price"].resample("1D").last().dropna().reset_index()
        if len(df_daily) >= 60:
            series[f"{sym}_REPO_DAILY"] = df_daily
        df_h1 = df_cat.set_index("date")["price"].resample("1h").last().dropna().reset_index()
        if len(df_h1) >= 500:
            series[f"{sym}_REPO_H1"] = df_h1

    return series

def barrido_mensual_walk_forward(nombre: str, df: pd.DataFrame, min_meses_warmup: int = 6) -> None:
    t0 = time.perf_counter()
    df = df.copy()
    df["ym"] = df["date"].dt.to_period("M")
    meses = sorted(df["ym"].unique())

    if len(meses) <= min_meses_warmup + 2:
        print(f"[SKIP] {nombre}: pocos meses ({len(meses)}) para barrido mensual.")
        return

    dt_dias = df["date"].diff().dropna().dt.total_seconds().median() / 86400.0
    factor_anual = 252.0 if dt_dias >= 0.8 else round(252.0 / max(dt_dias, 1e-5), 2)

    df["r"] = np.log(df["price"] / df["price"].shift(1))
    registros = []

    for i in range(min_meses_warmup, len(meses)):
        mes_obj = meses[i]
        df_train = df[df["ym"] < mes_obj]
        df_test = df[df["ym"] == mes_obj]

        r_tr = df_train["r"].dropna().values
        if len(r_tr) < 30 or len(df_test) == 0:
            continue

        P0 = float(df_train["price"].iloc[-1])
        real = float(df_test["price"].iloc[-1])
        n_pasos = len(df_test)
        T = n_pasos / factor_anual

        mu_a = float(np.mean(r_tr) * factor_anual)
        sig_a = float(np.std(r_tr, ddof=1) * np.sqrt(factor_anual))
        drift = (mu_a - 0.5 * sig_a ** 2) * T
        vol = sig_a * np.sqrt(T)
        if vol <= 1e-12:
            continue

        mediana = P0 * np.exp(drift)
        z_star = (np.log(real / P0) - drift) / vol
        pct = float(stats.norm.cdf(z_star) * 100.0)

        registros.append({
            "mes": str(mes_obj),
            "anio": mes_obj.year,
            "P0": P0,
            "real": real,
            "mediana": mediana,
            "z_star": z_star,
            "pct": pct,
            "ok_68": abs(z_star) <= 1.000,
            "ok_95": abs(z_star) <= 1.960,
            "ok_99": abs(z_star) <= 2.576,
            "ruptura": abs(z_star) > 1.960,
            "error_abs": abs(real - mediana),
        })

    res = pd.DataFrame(registros)
    dt_ms = (time.perf_counter() - t0) * 1000.0
    n_m = len(res)

    print("=" * 98)
    print(f" BARRIDO MENSUAL WALK-FORWARD: {nombre} | Meses evaluados: {n_m} ({res['mes'].iloc[0]} -> {res['mes'].iloc[-1]}) | Tiempo: {dt_ms:.1f} ms")
    print("=" * 98)
    print(f"  Cobertura 68% (esperado ~68.0%): {res['ok_68'].sum():3d} / {n_m} = {res['ok_68'].mean()*100:5.2f}%")
    print(f"  Cobertura 95% (esperado ~95.0%): {res['ok_95'].sum():3d} / {n_m} = {res['ok_95'].mean()*100:5.2f}%")
    print(f"  Cobertura 99% (esperado ~99.0%): {res['ok_99'].sum():3d} / {n_m} = {res['ok_99'].mean()*100:5.2f}%")
    print(f"  Rupturas formales (|z*| > 1.96): {res['ruptura'].sum():3d} / {n_m} = {res['ruptura'].mean()*100:5.2f}%")
    print(f"  Sesgo medio z* (ideal 0.00):     {res['z_star'].mean():+6.3f} | Desv. z* (ideal 1.00): {res['z_star'].std():5.3f}")
    print(f"  MAE Mediana:                     {res['error_abs'].mean():6.2f}")

    # Desglose por decadas o anos
    res["bloque"] = (res["anio"] // 10) * 10 if res["anio"].nunique() > 10 else res["anio"]
    grp = res.groupby("bloque").agg(
        meses=("mes", "count"),
        cob_68=("ok_68", lambda s: round(s.mean() * 100, 1)),
        cob_95=("ok_95", lambda s: round(s.mean() * 100, 1)),
        cob_99=("ok_99", lambda s: round(s.mean() * 100, 1)),
        z_medio=("z_star", lambda s: round(s.mean(), 3)),
        rupturas=("ruptura", "sum"),
    )
    print("\n  Desglose historico por periodo:")
    print(grp.to_string())

    # Top 8 rupturas mas extremas
    peores = res.reindex(res["z_star"].abs().sort_values(ascending=False).index).head(8)
    print("\n  Top 8 meses con mayor desviacion (rupturas / cisnes negros):")
    for _, row in peores.iterrows():
        print(f"    {row['mes']} | P0={row['P0']:7.2f} -> Real={row['real']:7.2f} (Med={row['mediana']:7.2f}) | z*={row['z_star']:+6.2f} (pct {row['pct']:5.1f}%)")
    print()

if __name__ == "__main__":
    series = localizar_todas_las_series()
    if not series:
        print("[AVISO] No se encontraron series historicas.")
    else:
        for nom, df_s in series.items():
            warmup = 12 if "1971" in nom else 4
            barrido_mensual_walk_forward(nom, df_s, min_meses_warmup=warmup)
