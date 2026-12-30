import time
import urllib.request
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parent.parent
OUT_CSV = ROOT / "estudio_probabilidad_grafica" / "usdjpy_1971_2026_daily.csv"

def construir_serie_1971_2026() -> pd.DataFrame:
    """Descarga FRED DEXJPUS (1971-presente) y fusiona con los datos locales hasta dic 2026."""
    df_fred = None
    # 1. Buscar si 'x time.xlsx' ya existe en cualquier carpeta de C:\Users\net42
    for local_x in Path(r"C:\Users\net42").rglob("x time.xlsx"):
        try:
            print(f"  [1/3] Encontrado archivo local original: {local_x}")
            df_fred = pd.read_excel(local_x)
            break
        except Exception:
            continue

    # 2. Si no esta en disco, descargar directo desde el endpoint CSV de FRED
    if df_fred is None:
        host = "https://stlouisfed.org"
        ruta = "/graph/fredgraph.csv?id=DEXJPUS"
        fred_url = host + ruta
        print(f"  [1/3] Descargando serie diaria oficial USD/JPY desde 1971 ({fred_url})...")
        req = urllib.request.Request(fred_url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=30) as resp:
            df_fred = pd.read_csv(resp)

    df_fred.columns = ["date", "price"]
    df_fred["price"] = pd.to_numeric(df_fred["price"], errors="coerce")
    df_fred = df_fred.dropna(subset=["price"])
    df_fred = df_fred[df_fred["price"] > 0]
    df_fred["date"] = pd.to_datetime(df_fred["date"])

    # Fusionar con cierres diarios reales de tus CSV locales (2024-2026)
    dfs_local = []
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
        col_p = next((cols_low[k] for k in ("close", "price", "x", "bid") if k in cols_low), None)
        if col_t and col_p:
            sub = df[[col_t, col_p]].rename(columns={col_t: "date", col_p: "price"}).dropna()
            sub["price"] = pd.to_numeric(sub["price"], errors="coerce")
            sub = sub[sub["price"] > 0].dropna()
            u = "ms" if sub["date"].iloc[0] > 1e11 else "s"
            sub["date"] = pd.to_datetime(sub["date"], unit=u)
            sub_d = sub.set_index("date")["price"].resample("1D").last().dropna().reset_index()
            sub_d["date"] = sub_d["date"].dt.normalize()
            dfs_local.append(sub_d)

    if dfs_local:
        df_loc = pd.concat(dfs_local, ignore_index=True).sort_values("date").drop_duplicates("date")
        df_full = pd.concat([df_fred, df_loc], ignore_index=True).sort_values("date").drop_duplicates("date", keep="last").reset_index(drop=True)
    else:
        df_full = df_fred.sort_values("date").drop_duplicates("date").reset_index(drop=True)

    OUT_CSV.parent.mkdir(parents=True, exist_ok=True)
    df_full.to_csv(OUT_CSV, index=False)
    print(f"  [2/3] Serie maestra guardada en {OUT_CSV.name}: {len(df_full):,} dias ({df_full['date'].iloc[0].date()} -> {df_full['date'].iloc[-1].date()})")
    return df_full

def ejecutar_barrido_total(df: pd.DataFrame) -> None:
    t0 = time.perf_counter()
    df = df.copy()
    df["ym"] = df["date"].dt.to_period("M")
    df["r"] = np.log(df["price"] / df["price"].shift(1))
    meses = sorted(df["ym"].unique())

    # Empezar desde Febrero 1971 (usando Enero 1971 como primer bloque) hasta el ultimo mes disponible
    registros = []
    for i in range(1, len(meses)):
        mes_obj = meses[i]
        df_train = df[df["ym"] < mes_obj]
        df_test = df[df["ym"] == mes_obj]

        r_tr = df_train["r"].dropna().values
        if len(r_tr) < 10 or len(df_test) == 0:
            continue

        P0 = float(df_train["price"].iloc[-1])
        real = float(df_test["price"].iloc[-1])
        n_pasos = len(df_test)
        T = n_pasos / 252.0

        mu_a = float(np.mean(r_tr) * 252.0)
        sig_a = float(np.std(r_tr, ddof=1) * np.sqrt(252.0))
        drift = (mu_a - 0.5 * sig_a ** 2) * T
        vol = sig_a * np.sqrt(T)
        if vol <= 1e-12:
            continue

        mediana = P0 * np.exp(drift)
        z_star = (np.log(real / P0) - drift) / vol
        pct = float(stats.norm.cdf(z_star) * 100.0)

        registros.append({
            "mes": str(mes_obj),
            "decada": (mes_obj.year // 10) * 10,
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

    print("\n" + "=" * 98)
    print(f" BARRIDO MENSUAL COMPLETO USD/JPY (1971 -> 2026) | Total meses evaluados: {n_m} ({res['mes'].iloc[0]} -> {res['mes'].iloc[-1]}) | {dt_ms:.1f} ms")
    print("=" * 98)
    print(f"  TASA DE ACIERTO 68% (meta ~68.0%): {res['ok_68'].sum():3d} / {n_m} = {res['ok_68'].mean()*100:5.2f}%")
    print(f"  TASA DE ACIERTO 95% (meta ~95.0%): {res['ok_95'].sum():3d} / {n_m} = {res['ok_95'].mean()*100:5.2f}%")
    print(f"  TASA DE ACIERTO 99% (meta ~99.0%): {res['ok_99'].sum():3d} / {n_m} = {res['ok_99'].mean()*100:5.2f}%")
    print(f"  Rupturas formales (|z*| > 1.96):   {res['ruptura'].sum():3d} / {n_m} = {res['ruptura'].mean()*100:5.2f}%")
    print(f"  Sesgo medio z* (ideal 0.00):       {res['z_star'].mean():+6.3f} | Desv. z* (ideal 1.00): {res['z_star'].std():5.3f}")
    print(f"  MAE Mediana Global:                {res['error_abs'].mean():6.2f}")

    grp = res.groupby("decada").agg(
        meses=("mes", "count"),
        cob_68=("ok_68", lambda s: round(s.mean() * 100, 1)),
        cob_95=("ok_95", lambda s: round(s.mean() * 100, 1)),
        cob_99=("ok_99", lambda s: round(s.mean() * 100, 1)),
        z_medio=("z_star", lambda s: round(s.mean(), 3)),
        rupturas=("ruptura", "sum"),
    )
    print("\n  Desglose historico por decada (1970s -> 2020s):")
    print(grp.to_string())

    peores = res.reindex(res["z_star"].abs().sort_values(ascending=False).index).head(12)
    print("\n  Top 12 meses con mayor ruptura en 55 anos:")
    for _, row in peores.iterrows():
        print(f"    {row['mes']} | P0={row['P0']:7.2f} -> Real={row['real']:7.2f} (Med={row['mediana']:7.2f}) | z*={row['z_star']:+6.2f} (pct {row['pct']:5.1f}%)")
    print()

if __name__ == "__main__":
    df_1971_2026 = construir_serie_1971_2026()
    ejecutar_barrido_total(df_1971_2026)
