import argparse
import sys
from datetime import datetime, timezone, timedelta
from pathlib import Path
import MetaTrader5 as mt5
import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

PIZARRON_SHADOW_CSV = Path("quant_lab/pizarron_shadow_ultralow.csv")
DEMO_CSV = Path("quant_lab/bitacora_demo_mt5.csv")
REAL_SIM_CSV = Path("quant_lab/pizarron_cuenta_real_mxn.csv")

def obtener_point_size(sym: str) -> float:
    s = sym.upper()
    if "JPY" in s:
        return 0.01
    if any(k in s for k in ("BTC", "ETH")):
        return 1.00
    if any(k in s for k in ("GOLD", "XAU", "OIL", "BRENT", "SILVER", "XAG", "US30", "US100", "US500", "GER40", "UK100", "JP225")):
        return 0.01
    return 0.0001

def auditar_pista_demo() -> None:
    filas_demo = []
    if mt5.initialize():
        f_ini = datetime(2026, 1, 1, tzinfo=timezone.utc)
        f_fin = datetime.now(timezone.utc) + timedelta(days=1)
        deals = mt5.history_deals_get(f_ini, f_fin)
        orders = mt5.history_orders_get(f_ini, f_fin)

        mapa_ordenes = {int(o.ticket): float(o.price_open) for o in orders} if orders else {}
        if deals:
            por_pos = {}
            for d in deals:
                if d.entry in (mt5.DEAL_ENTRY_IN, mt5.DEAL_ENTRY_OUT):
                    por_pos.setdefault(int(d.position_id), []).append(d)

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
                slip_pips = (((px_ejec - px_sol) / pt) if lado == "BUY" else ((px_sol - px_ejec) / pt)) if px_sol > 0 else 0.0

                info_sym = mt5.symbol_info(sym)
                spread_pips = (float(info_sym.spread) * float(info_sym.point) / pt) if info_sym else 0.0
                dt_in = datetime.fromtimestamp(int(d_in.time), tz=timezone.utc)
                px_cierre = float(d_out.price) if d_out else 0.0
                pips_netos = (((px_cierre - px_ejec) / pt) if lado == "BUY" else ((px_ejec - px_cierre) / pt)) if d_out else 0.0
                pnl_usd = float(d_out.profit + d_out.swap + d_out.commission) if d_out else 0.0

                filas_demo.append({
                    "ticket_id": pid,
                    "fecha": dt_in.strftime("%Y-%m-%d"),
                    "dia": dt_in.strftime("%A"),
                    "hora_utc": dt_in.strftime("%H:%M:%S"),
                    "activo": sym,
                    "lado": lado,
                    "lotes": float(d_in.volume),
                    "spread_pips": round(spread_pips, 2),
                    "slippage_pips": round(slip_pips, 2),
                    "pips_netos": round(pips_netos, 2),
                    "pnl_usd": round(pnl_usd, 2),
                    "resultado_r": round(pnl_usd / 13.45, 3) if pnl_usd != 0 else 0.0,
                    "estado": "CERRADA" if d_out else "ABIERTA",
                })
        mt5.shutdown()

    df_demo = pd.DataFrame(filas_demo)
    df_demo.to_csv(DEMO_CSV, index=False)

    print("=" * 108)
    print(" PISTA A — AUDITORIA EXCLUSIVA CUENTA DEMO STANDARD MT5 (#346699306 - USD)")
    print("=" * 108)
    if len(df_demo) > 0:
        arr_d = df_demo["resultado_r"].values
        pf_d = float(arr_d[arr_d > 0].sum() / max(np.abs(arr_d[arr_d < 0]).sum(), 1e-9))
        print(f"  * Operaciones Demo : N={len(df_demo):2d} | WinRate={(arr_d>0).mean()*100:5.1f}% | PF={pf_d:4.2f}")
        print(f"  * Ejecucion MT5    : SpreadMed={df_demo['spread_pips'].median():5.2f} pips | SlippageMed={df_demo['slippage_pips'].median():+5.2f} pips")
        print(f"  * Bitacora guardada: {DEMO_CSV}")
    else:
        print("  * Sin operaciones cerradas en el periodo consultado.")
    print("=" * 108)

def auditar_pista_real() -> None:
    slippage_empirico_pips = 0.20
    if DEMO_CSV.exists():
        df_prev = pd.read_csv(DEMO_CSV)
        if len(df_prev) > 0 and "slippage_pips" in df_prev.columns:
            s_med = float(df_prev["slippage_pips"].median())
            if s_med > 0:
                slippage_empirico_pips = s_med

    filas_real = []
    if PIZARRON_SHADOW_CSV.exists():
        df_sh = pd.read_csv(PIZARRON_SHADOW_CSV)
        balance_mxn = 3000.00
        peak_mxn = 3000.00
        escudo = False

        for idx, r in df_sh.iterrows():
            sym = str(r["activo"])
            pt = obtener_point_size(sym)
            p_in, p_sl = float(r["entrada"]), float(r["sl"])
            lado = "BUY" if str(r["lado"]) == "LONG" else "SELL"
            dist_sl_pips = abs(p_in - p_sl) / pt

            dd_now = (peak_mxn - balance_mxn) / max(peak_mxn, 1e-9)
            if balance_mxn >= 3000.00 * 1.40 or dd_now >= 0.12:
                escudo = True
            riesgo_pct = 0.0125 if escudo else 0.045
            riesgo_mxn = balance_mxn * riesgo_pct

            penalizacion_slip_r = slippage_empirico_pips / max(dist_sl_pips, 1.0)
            res_r_real = float(r["resultado_r"]) - penalizacion_slip_r
            pnl_mxn = riesgo_mxn * res_r_real
            balance_mxn = max(balance_mxn + pnl_mxn, 0.0)
            peak_mxn = max(peak_mxn, balance_mxn)

            filas_real.append({
                "sim_id": f"UL-{idx+1:04d}",
                "fecha": str(r["fecha"]),
                "activo": sym,
                "lado": lado,
                "modo_riesgo": "ESCUDO_1.25%" if escudo else "SPRINT_4.5%",
                "spread_ultralow_pips": 0.75,
                "slippage_aplicado_pips": round(slippage_empirico_pips, 2),
                "resultado_r_neto": round(res_r_real, 4),
                "pnl_mxn": round(pnl_mxn, 2),
                "balance_mxn": round(balance_mxn, 2),
            })

    df_real = pd.DataFrame(filas_real)
    df_real.to_csv(REAL_SIM_CSV, index=False)

    print("=" * 108)
    print(" PISTA B — AUDITORIA EXCLUSIVA PAPER TRADING CUENTA REAL ($3,000.00 MXN - XM ULTRA LOW MICRO)")
    print("=" * 108)
    if len(df_real) > 0:
        arr_r = df_real["resultado_r_neto"].values
        pf_r = float(arr_r[arr_r > 0].sum() / max(np.abs(arr_r[arr_r < 0]).sum(), 1e-9))
        bal_fin = float(df_real["balance_mxn"].iloc[-1])
        print(f"  * Operaciones Shadow : N={len(df_real):2d} | WinRate={(arr_r>0).mean()*100:5.1f}% | PF={pf_r:4.2f}")
        print(f"  * Costos Ultra Low   : Spread=0.75 pips | Slippage Empirico={slippage_empirico_pips:+4.2f} pips")
        print(f"  * Capital Simulado   : Inicio=$3,000.00 MXN -> Final=${bal_fin:8.2f} MXN ({(bal_fin/3000.0-1)*100:+.1f}%)")
        print(f"  * Bitacora guardada  : {REAL_SIM_CSV}")
    print("=" * 108)

def main() -> None:
    parser = argparse.ArgumentParser(description="Auditor aislado de Pista Demo o Pista Real Ultra Low")
    parser.add_argument("--modo", required=True, choices=["demo", "real"], help="Pista unica a ejecutar: demo o real")
    args = parser.parse_args()
    if args.modo == "demo":
        auditar_pista_demo()
    else:
        auditar_pista_real()

if __name__ == "__main__":
    main()
