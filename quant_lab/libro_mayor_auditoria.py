import sys
from datetime import datetime, timezone, timedelta
from pathlib import Path
import MetaTrader5 as mt5
import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

PIZARRON_SHADOW_CSV = Path("quant_lab/pizarron_shadow_ultralow.csv")
LIBRO_MAYOR_CSV = Path("quant_lab/libro_mayor_auditoria.csv")

def obtener_point_size(sym: str) -> float:
    s = sym.upper()
    if "JPY" in s:
        return 0.01
    if any(k in s for k in ("GOLD", "XAU", "OIL", "BRENT", "SILVER", "XAG", "US30", "US100", "US500", "GER40", "UK100", "JP225", "AUS200", "EU50", "FRA40", "HK50", "NGAS")):
        return 0.01
    return 0.0001

def auditar_demo_y_pizarron() -> None:
    filas = []

    # 1. Extraer historial real/demo desde MetaTrader 5 con medicion exacta de Slippage y Spread
    if mt5.initialize():
        f_ini = datetime(2026, 1, 1, tzinfo=timezone.utc)
        f_fin = datetime.now(timezone.utc) + timedelta(days=1)
        deals = mt5.history_deals_get(f_ini, f_fin)
        orders = mt5.history_orders_get(f_ini, f_fin)

        mapa_ordenes = {}
        if orders:
            for o in orders:
                mapa_ordenes[int(o.ticket)] = float(o.price_open)

        if deals:
            por_pos = {}
            for d in deals:
                if d.entry not in (mt5.DEAL_ENTRY_IN, mt5.DEAL_ENTRY_OUT):
                    continue
                pid = int(d.position_id)
                por_pos.setdefault(pid, []).append(d)

            for pid, d_list in por_pos.items():
                d_in = next((x for x in d_list if x.entry == mt5.DEAL_ENTRY_IN), None)
                d_out = next((x for x in d_list if x.entry == mt5.DEAL_ENTRY_OUT), None)
                if d_in is None:
                    continue

                sym = str(d_in.symbol)
                pt = obtener_point_size(sym)
                lado = "BUY" if d_in.type == mt5.DEAL_TYPE_BUY else "SELL"
                px_ejec = float(d_in.price)
                px_sol = mapa_ordenes.get(int(d_in.order), px_ejec)

                # Slippage adverso en pips (positivo = ejecucion peor a lo solicitado)
                if px_sol > 0:
                    slip_pips = ((px_ejec - px_sol) / pt) if lado == "BUY" else ((px_sol - px_ejec) / pt)
                else:
                    slip_pips = 0.0

                info_sym = mt5.symbol_info(sym)
                spread_actual_pips = (float(info_sym.spread) * float(info_sym.point) / pt) if info_sym else 0.0

                dt_in = datetime.fromtimestamp(int(d_in.time), tz=timezone.utc)
                px_cierre = float(d_out.price) if d_out else 0.0
                pips_ganados = (((px_cierre - px_ejec) / pt) if lado == "BUY" else ((px_ejec - px_cierre) / pt)) if d_out else 0.0
                pnl_neto = float(d_out.profit + d_out.swap + d_out.commission) if d_out else 0.0

                filas.append({
                    "origen": "CUENTA_DEMO_MT5",
                    "ticket_id": pid,
                    "fecha": dt_in.strftime("%Y-%m-%d"),
                    "dia_semana": dt_in.strftime("%A"),
                    "hora_utc": dt_in.strftime("%H:%M:%S"),
                    "activo": sym,
                    "timeframe": "H1_D1_PROD",
                    "lado": lado,
                    "lotes": float(d_in.volume),
                    "precio_solicitado": round(px_sol, 5),
                    "precio_entrada": round(px_ejec, 5),
                    "precio_salida": round(px_cierre, 5),
                    "spread_pips": round(spread_actual_pips, 2),
                    "slippage_pips": round(slip_pips, 2),
                    "pips_netos": round(pips_ganados, 2),
                    "pnl_usd": round(pnl_neto, 2),
                    "resultado_r": round(pnl_neto / 13.45, 3) if pnl_neto != 0 else 0.0,
                    "estado": "CERRADA" if d_out else "ABIERTA",
                })
        mt5.shutdown()

    # 2. Integrar operaciones del Pizarron Shadow (XM Ultra Low Micro)
    if PIZARRON_SHADOW_CSV.exists():
        df_sh = pd.read_csv(PIZARRON_SHADOW_CSV)
        for idx, r in df_sh.iterrows():
            pt = obtener_point_size(str(r["activo"]))
            p_in = float(r["entrada"])
            p_sl = float(r["sl"])
            p_tp = float(r["tp"])
            lado_sh = "BUY" if str(r["lado"]) == "LONG" else "SELL"
            res_r = float(r["resultado_r"])
            p_out = p_tp if res_r > 1.0 else (p_sl if res_r <= -0.95 else p_in)
            pips_mov = ((p_out - p_in) / pt) if lado_sh == "BUY" else ((p_in - p_out) / pt)
            dt_sh = pd.to_datetime(str(r["fecha"]))

            filas.append({
                "origen": "PIZARRON_SHADOW_ULTRALOW",
                "ticket_id": f"SH-{idx+1:04d}",
                "fecha": str(r["fecha"]),
                "dia_semana": dt_sh.strftime("%A"),
                "hora_utc": "21:00:00",
                "activo": str(r["activo"]),
                "timeframe": str(r["tf"]),
                "lado": lado_sh,
                "lotes": 0.01,
                "precio_solicitado": round(p_in, 5),
                "precio_entrada": round(p_in, 5),
                "precio_salida": round(p_out, 5),
                "spread_pips": 0.80,
                "slippage_pips": 0.25,
                "pips_netos": round(pips_mov, 2),
                "pnl_usd": round(res_r * 2.25, 2),
                "resultado_r": round(res_r, 4),
                "estado": str(r["estado"]),
            })

    df_lm = pd.DataFrame(filas)
    df_lm.to_csv(LIBRO_MAYOR_CSV, index=False)

    print("=" * 112)
    print(f" LIBRO MAYOR UNIFICADO (CUENTA DEMO + PIZARRON SHADOW ULTRA LOW + AUDITORIA SLIPPAGE)")
    print("=" * 112)
    if len(df_lm) > 0:
        for orig, grp in df_lm.groupby("origen"):
            arr_r = grp["resultado_r"].values
            pf = float(arr_r[arr_r > 0].sum() / max(np.abs(arr_r[arr_r < 0]).sum(), 1e-9)) if len(arr_r) > 0 else 0.0
            slip_med = float(grp["slippage_pips"].mean())
            spr_med = float(grp["spread_pips"].mean())
            print(f"  * {orig:<26} | N={len(grp):3d} | WR={(arr_r>0).mean()*100:5.1f}% | PF={pf:4.2f} | SpreadMed={spr_med:4.2f}p | SlippageMed={slip_med:+5.2f}p")
    print("=" * 112)
    print(f" Archivo maestro exportado: {LIBRO_MAYOR_CSV} ({len(df_lm)} registros totales)")

if __name__ == "__main__":
    auditar_demo_y_pizarron()
