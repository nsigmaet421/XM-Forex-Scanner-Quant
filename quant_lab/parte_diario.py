import json
from datetime import datetime, timezone
from pathlib import Path
import pandas as pd
import MetaTrader5 as mt5

ROOT = Path(__file__).resolve().parent.parent
OUT_ESTADO = ROOT / "estado_planta.json"
CSV_BIT = ROOT / "quant_lab" / "bitacora_ia.csv"
JSON_REP = ROOT / "quant_lab" / "reporte_ia.json"

def main() -> None:
    estado = {
        "schema": "parte_diario_relevo_iso_7_5_v1",
        "generado_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "generado_puebla": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "cuenta": {},
        "posiciones_abiertas": [],
        "ordenes_pendientes": [],
        "progreso_ml_bitacora": {"total_fotos": 0, "etiquetadas": 0, "meta": 50},
        "cinco_cicatrices_empiricas": [
            "1. No comprar BTCUSD# por tocar Z-VWAP <= -1.90 sin absorcion confirmada (Win4h=47.4%, ratio MFE/MAE=0.65x).",
            "2. Prohibido operar en Rollover Bancario (22:00-00:00 UTC) o con peaje Spread/ATR > 10%.",
            "3. Setup certificado fuera de muestra: GOLD# SHORT Tendencia Londres/NY (07:00-17:00 UTC, Bajo EMA200, Hurst>0.55, SL=1.5xATR, TP=2.0R -> PF_TCA=1.63).",
            "4. En BTCUSD#, usar SL amplio (2.0x ATR) para sobrevivir ruido de curtosis (+4.0); SL estrechos (1.0-1.3x) son barridos por mechas.",
            "5. Descartar senales redundantes en tiempo real cuando la unicidad concurrente u_i <= 0.5 (ventana 3h).",
            "6. No estrangular trades tendenciales (GOLD# SHORT) con Breakeven prematuro (+0.85R/+1.35R): degrada el PF de 1.22 (+$85.92) a 0.61 (-$158.33). Dejar correr libre entre SL=1.5xATR y TP=2.0R.",
            "7. Lista Blanca Multi-Activo para Rupturas H1 (Hurst>0.56, RVOL>0.90x, SL=1.5ATR, TP=2.0R): GOLD# SHORT, OILCash#, AUDUSD#, US30Cash#, EURUSD#, GBPUSD# (WR OOS=61.6%, PF=2.22, +$307.08 en 60 trades). Vetar rupturas directas en cruces JPY y Cripto.",
            "8. Mejora DMAIC Lean Six Sigma (Body Efficiency >= 0.45 + |Z_FFD d=0.40| > 0.50 + Segregacion Pareto LZ<0.85 solo en GOLD/OIL/GBP/EUR): eleva WR EWMA a 66.0%, PF a 2.41, MaxDD -4.4% y proyeccion 60 trades a +$345.71 USD.",
            "9. Medidor Institucional de Pips (Nivel Sigma >= 2.50s + SL/TP hibrido 0.5*ATR + 0.3*HAR-RV + 0.2*Mediana): eleva WR OOS a 67.5% (EWMA 71.8%), PF a 2.86, MaxDD -3.9% y proyeccion 60 trades a +$410.92 USD (+45.8%), concentrando disparos en GOLD# SHORT (PF=4.25), OILCash# (PF=2.82) y US30Cash# (PF=2.14).",
            "10. Yang-Zhang Squeeze Breakout (s_yz <= P65): NO bloquear compresion (<P10) en GOLD# SHORT, sino vetar entradas tardias en euforia (>P65). Eleva WR real a 68.2% (EWMA 73.0%), PF a 2.68 y proyeccion 60 trades a +$385.51 USD.",
            "11. Gestion Disruptiva Six Sigma (3.0% equity inicial hasta +30% de ganancia -> Freno automatico al 1.0%): corona meta +40% en 14.0 trades (~3.8 semanas) con MaxDD mediano -5.2% y 0.00% probabilidad de ruina.",
            "12. Punto Dulce Frontera Eficiente (Sprint 4.5% equity -> Escudo Six Sigma 1.25% al coronar +40% o freno DD 15%): alcanza meta +40% en 8.0 trades (~2.2 semanas) y proyecta +175% a 60 trades ($2,465 USD Demo / $8,248 MXN Real) con MaxDD mediano -5.2%."
        ],
        "setup_certificado_vigente": {
            "nombre": "GOLD# SHORT Tendencia Londres/NY (H1)",
            "ventana_utc": "07:00 - 17:00 UTC (01:00 - 11:00 Puebla)",
            "reglas": "Close < EMA200 H1 + Hurst DFA-1 > 0.55 + Ruptura min 8h | SL=1.5xATR | TP=2.0R",
            "metricas_oos": {"pf_oos": 1.47, "pf_tca_slippage": 1.63, "ev_tca": "+0.332R"}
        },
        "ultimo_escaneo_resumen": {}
    }

    if mt5.initialize():
        acc = mt5.account_info()
        if acc:
            estado["cuenta"] = {"login": acc.login, "balance": round(acc.balance, 2), "equity": round(acc.equity, 2), "currency": acc.currency}
        for p in (mt5.positions_get() or []):
            estado["posiciones_abiertas"].append({"ticket": p.ticket, "symbol": p.symbol, "vol": p.volume, "open": p.price_open, "sl": p.sl, "tp": p.tp, "pnl": round(p.profit, 2)})
        for o in (mt5.orders_get() or []):
            estado["ordenes_pendientes"].append({"ticket": o.ticket, "symbol": o.symbol, "vol": o.volume_current, "price": o.price_open, "sl": o.sl, "tp": o.tp})
        mt5.shutdown()

    if CSV_BIT.exists():
        df_b = pd.read_csv(CSV_BIT)
        etq = int(df_b["meta_label"].notna().sum()) if "meta_label" in df_b.columns else 0
        estado["progreso_ml_bitacora"] = {"total_fotos": len(df_b), "etiquetadas": etq, "meta": 50}

    if JSON_REP.exists():
        rep = json.loads(JSON_REP.read_text(encoding="utf-8"))
        estado["ultimo_escaneo_resumen"] = {
            "timestamp_puebla": rep.get("timestamp_puebla"),
            "sesion": rep.get("session_liquidity_clock", {}).get("session"),
            "radar_oportunidades": rep.get("systemic_portfolio_analytics", {}).get("opportunity_radar_9_assets", [])
        }

    txt = json.dumps(estado, indent=2, ensure_ascii=False)
    OUT_ESTADO.write_text(txt, encoding="utf-8")
    print(txt)

if __name__ == "__main__":
    main()