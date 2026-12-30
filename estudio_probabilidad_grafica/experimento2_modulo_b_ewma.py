import time
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent

def cargar_usdjpy_m1() -> pd.DataFrame:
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
        col_p = next((cols_low[k] for k in ("close", "price", "x", "bid") if k in cols_low), None)
        if col_t and col_p:
            sub = df[[col_t, col_p]].rename(columns={col_t: "date", col_p: "price"}).dropna()
            sub["price"] = pd.to_numeric(sub["price"], errors="coerce")
            sub = sub[sub["price"] > 0].dropna()
            u = "ms" if sub["date"].iloc[0] > 1e11 else "s"
            sub["date"] = pd.to_datetime(sub["date"], unit=u)
            dfs.append(sub)
    return pd.concat(dfs, ignore_index=True).sort_values("date").drop_duplicates("date").reset_index(drop=True)

def comparar_modelos_intradia(nombre: str, df: pd.DataFrame, horizonte_velas: int = 32, n_cortes: int = 120) -> None:
    t0 = time.perf_counter()
    df = df.copy()
    df["r"] = np.log(df["price"] / df["price"].shift(1))
    df = df.dropna(subset=["r"]).reset_index(drop=True)
    df["sig_ewma"] = df["r"].ewm(span=60, adjust=False).std(bias=False)
    df = df.dropna(subset=["sig_ewma"]).reset_index(drop=True)

    n = len(df)
    cortes = np.linspace(int(n * 0.25), n - horizonte_velas - 1, n_cortes, dtype=int)

    stats_mod = {
        "M1_ModA_Clasico":  {"68": 0, "95": 0, "99": 0, "anchos_95": []},
        "M2_ModB_EWMA":     {"68": 0, "95": 0, "99": 0, "anchos_95": []},
        "M3_ModB_Empirico": {"68": 0, "95": 0, "99": 0, "anchos_95": []},
    }

    for idx in cortes:
        P0 = float(df["price"].iloc[idx])
        real = float(df["price"].iloc[idx + horizonte_velas])
        log_ret_real = np.log(real / P0)

        r_hist = df["r"].iloc[: idx + 1].values
        sig_hist = df["sig_ewma"].iloc[: idx + 1].values

        # M1: Modulo A Clasico (ventana expansiva)
        mu_1 = float(np.mean(r_hist))
        sig_1 = float(np.std(r_hist, ddof=1))
        drift_1 = (mu_1 - 0.5 * sig_1 ** 2) * horizonte_velas
        vol_1 = sig_1 * np.sqrt(horizonte_velas)
        for niv, z in [("68", 1.0), ("95", 1.96), ("99", 2.576)]:
            if (drift_1 - z * vol_1) <= log_ret_real <= (drift_1 + z * vol_1):
                stats_mod["M1_ModA_Clasico"][niv] += 1
        stats_mod["M1_ModA_Clasico"]["anchos_95"].append(2 * 1.96 * vol_1 * 100)

        # M2: Modulo B EWMA (centro estable mu=0 + sig_ewma actual)
        sig_ew = float(sig_hist[-1])
        drift_2 = -0.5 * (sig_ew ** 2) * horizonte_velas
        vol_2 = sig_ew * np.sqrt(horizonte_velas)
        for niv, z in [("68", 1.0), ("95", 1.96), ("99", 2.576)]:
            if (drift_2 - z * vol_2) <= log_ret_real <= (drift_2 + z * vol_2):
                stats_mod["M2_ModB_EWMA"][niv] += 1
        stats_mod["M2_ModB_EWMA"]["anchos_95"].append(2 * 1.96 * vol_2 * 100)

        # M3: Modulo B EWMA + Cuantiles Empiricos de retornos estandarizados
        acc_r = pd.Series(r_hist).rolling(horizonte_velas).sum().values
        valid = ~np.isnan(acc_r)
        sig_base = np.roll(sig_hist, horizonte_velas)
        valid[:horizonte_velas] = False
        z_emp = acc_r[valid] / np.maximum(sig_base[valid] * np.sqrt(horizonte_velas), 1e-12)

        q_lo_68, q_hi_68 = np.quantile(z_emp, [0.16, 0.84])
        q_lo_95, q_hi_95 = np.quantile(z_emp, [0.025, 0.975])
        q_lo_99, q_hi_99 = np.quantile(z_emp, [0.005, 0.995])

        for niv, (ql, qh) in [("68", (q_lo_68, q_hi_68)), ("95", (q_lo_95, q_hi_95)), ("99", (q_lo_99, q_hi_99))]:
            if (ql * vol_2) <= log_ret_real <= (qh * vol_2):
                stats_mod["M3_ModB_Empirico"][niv] += 1
        stats_mod["M3_ModB_Empirico"]["anchos_95"].append((q_hi_95 - q_lo_95) * vol_2 * 100)

    dt_ms = (time.perf_counter() - t0) * 1000.0
    print("=" * 98)
    print(f" TORNEO INTRADIARIO EN RAM: {nombre} | Horizonte={horizonte_velas} velas | Cortes={n_cortes} | {dt_ms:.1f} ms")
    print("=" * 98)
    print(" Modelo               | Cob 68% (meta 68%) | Cob 95% (meta 95%) | Cob 99% (meta 99%) | Ancho Banda 95%")
    print("-" * 98)
    for m_nom, d in stats_mod.items():
        c68 = d["68"] / n_cortes * 100
        c95 = d["95"] / n_cortes * 100
        c99 = d["99"] / n_cortes * 100
        ancho = float(np.mean(d["anchos_95"]))
        print(f" {m_nom:20s} | {d['68']:3d}/{n_cortes} ({c68:5.1f}%)   | {d['95']:3d}/{n_cortes} ({c95:5.1f}%)   | "
              f"{d['99']:3d}/{n_cortes} ({c99:5.1f}%)   |   {ancho:5.2f}%")
    print()

if __name__ == "__main__":
    df_m1 = cargar_usdjpy_m1()
    df_m15 = df_m1.set_index("date")["price"].resample("15min").last().dropna().reset_index()
    df_1h = df_m1.set_index("date")["price"].resample("1h").last().dropna().reset_index()

    comparar_modelos_intradia("USDJPY_M15 (8 horas = 32 velas)", df_m15, horizonte_velas=32, n_cortes=120)
    comparar_modelos_intradia("USDJPY_1H (24 horas = 24 velas)", df_1h, horizonte_velas=24, n_cortes=120)
