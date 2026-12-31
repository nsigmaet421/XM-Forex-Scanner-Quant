from datetime import datetime, timedelta, timezone
from pathlib import Path
import numpy as np
import pandas as pd
import MetaTrader5 as mt5

ROOT_LAB = Path(__file__).resolve().parent
CSV_BITACORA = ROOT_LAB / "bitacora_ia.csv"

def emparejar_deals_con_bitacora(df_bit: pd.DataFrame, deals_cerrados: list[dict], max_lag_min: int = 45) -> pd.DataFrame:
    df = df_bit.copy()
    for col, default in [("deal_ticket", 0), ("pnl_neto", np.nan), ("meta_label", np.nan)]:
        if col not in df.columns:
            df[col] = default

    df["ts_dt"] = pd.to_datetime(df["timestamp_utc"], utc=True)
    tickets_ya = set(df["deal_ticket"].dropna().astype(int).tolist()) - {0}

    for d in deals_cerrados:
        tk = int(d["ticket"])
        if tk in tickets_ya:
            continue
        t_open = d["time_open_utc"]
        sym = d["symbol"]

        candidatos = df[(df["symbol"] == sym) & (df["ts_dt"] <= t_open) & (df["deal_ticket"].fillna(0) == 0)].copy()
        if candidatos.empty:
            continue
        candidatos["lag_min"] = (t_open - candidatos["ts_dt"]).dt.total_seconds() / 60.0
        validos = candidatos[candidatos["lag_min"] <= max_lag_min]
        if validos.empty:
            continue

        idx_mejor = validos["lag_min"].idxmin()
        pnl = float(d["pnl_neto"])
        df.loc[idx_mejor, "deal_ticket"] = tk
        df.loc[idx_mejor, "pnl_neto"] = round(pnl, 2)
        df.loc[idx_mejor, "meta_label"] = 1 if pnl > 0 else 0
        tickets_ya.add(tk)

    return df.drop(columns=["ts_dt"])

def metrologia_ml() -> bool:
    t0 = datetime(2026, 12, 31, 12, 0, tzinfo=timezone.utc)
    df_s = pd.DataFrame([
        {"timestamp_utc": t0.strftime("%Y-%m-%dT%H:%M:%SZ"), "symbol": "BTCUSD#", "hurst_dfa1": 0.62},
        {"timestamp_utc": (t0 + timedelta(hours=2)).strftime("%Y-%m-%dT%H:%M:%SZ"), "symbol": "GOLD#", "hurst_dfa1": 0.48},
    ])
    deals_s = [
        {"ticket": 1001, "symbol": "BTCUSD#", "time_open_utc": t0 + timedelta(minutes=10), "pnl_neto": 10.0},
        {"ticket": 1002, "symbol": "GOLD#", "time_open_utc": t0 + timedelta(hours=3), "pnl_neto": -5.0},
    ]
    res = emparejar_deals_con_bitacora(df_s, deals_s)
    res2 = emparejar_deals_con_bitacora(res, deals_s)
    return bool(res.loc[0, "meta_label"] == 1 and pd.isna(res.loc[1, "meta_label"]) and res.equals(res2))

def main() -> None:
    if not metrologia_ml():
        print("[FALLO METROLOGIA RAM] Error en emparejamiento ML.")
        return

    if not CSV_BITACORA.exists():
        print("[INFO] Aun no existe bitacora_ia.csv. Corre primero reporte_ia.py.")
        return

    if not mt5.initialize():
        print("[ERROR] Abre MetaTrader 5 antes de sincronizar la bitacora ML.")
        return

    ahora = datetime.now(timezone.utc)
    deals = mt5.history_deals_get(ahora - timedelta(days=30), ahora) or []
    mt5.shutdown()

    # Agrupar por position_id para obtener tiempo exacto de apertura y PnL neto de cierre
    posiciones = {}
    for d in deals:
        if d.position_id == 0:
            continue
        p = posiciones.setdefault(d.position_id, {"symbol": d.symbol, "time_open": None, "pnl_neto": 0.0, "cerrada": False, "ticket": d.ticket})
        if d.entry == mt5.DEAL_ENTRY_IN:
            p["time_open"] = datetime.fromtimestamp(d.time, tz=timezone.utc)
        elif d.entry == mt5.DEAL_ENTRY_OUT:
            p["pnl_neto"] += float(d.profit + d.swap + d.commission)
            p["cerrada"] = True
            p["ticket"] = d.ticket

    cerrados = [
        {"ticket": v["ticket"], "symbol": v["symbol"], "time_open_utc": v["time_open"], "pnl_neto": v["pnl_neto"]}
        for v in posiciones.values() if v["cerrada"] and v["time_open"] is not None
    ]

    df_bit = pd.read_csv(CSV_BITACORA)
    antes = int(df_bit["meta_label"].notna().sum()) if "meta_label" in df_bit.columns else 0
    df_act = emparejar_deals_con_bitacora(df_bit, cerrados)
    despues = int(df_act["meta_label"].notna().sum())
    df_act.to_csv(CSV_BITACORA, index=False)

    print("=" * 96)
    print(f" QUANT LAB — SINCRONIZADOR DE DATASET ML (META-LABELING) | {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f" Metrologia RAM: PASS | Trades cerrados en MT5 (30d): {len(cerrados)}")
    print(f" Filas etiquetadas en bitacora_ia.csv: {antes} -> {despues} (+{despues - antes} nuevas) | Meta ML: 50-80")
    print("=" * 96)

if __name__ == "__main__":
    main()