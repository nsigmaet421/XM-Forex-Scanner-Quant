from xm_forex import oms_direct, pareto_vault
# CLI: python main.py --once | --monitor. Solo analisis y simulacion.
# v6.0.0: historial incremental (30 velas) sobre cache local/MT5.
# Lee tf_fast y tf_slow dinamicamente desde config.json.
import argparse
import time
import pandas as pd
from xm_forex import db, data, strategy, simulator, risk, notify, history
from xm_forex.news_shield import check_news_block
from xm_forex.mt5_bridge import export_order_to_mt5, export_close_to_mt5
from xm_forex.ml_exit import should_close_early
from xm_forex.ml_filter import extract_ml_features, predict_win_prob
from xm_forex.settings import CFG

_TF_MAX_AGE_H = {"15min": 1.0, "1h": 3.0, "4h": 12.0, "1day": 48.0}


def _hist(pair, interval, full_size):
    # Si hay CSV local, pide solo 30 velas recientes y hace merge.
    return history.ensure_history(pair, interval, full_size=full_size)


def scan_once():
    try:
        oee_six_sigma.imprimir_tablero_industrial()
    except Exception:
        pass
    try:
        import MetaTrader5 as _mt5
        if _mt5.initialize():
            _acc = _mt5.account_info()
            if _acc is not None:
                pareto_vault.evaluar_hitos_pareto(float(_acc.balance))
    except Exception:
        pass
    try:
        oms_direct.manage_breakeven_direct()
    except Exception:
        pass
    db.init_db()
    from xm_forex.ml_filter import MODEL_PATH
    if CFG.get("strategy", {}).get("use_ml_filter", False):
        need_retrain = (not MODEL_PATH.exists()) or ((pd.Timestamp.now(tz="UTC").timestamp() - MODEL_PATH.stat().st_mtime) > 30 * 86400)
        if need_retrain:
            import subprocess, sys
            print("[ML Online] Reentrenando modelo con historial reciente...")
            subprocess.run([sys.executable, "run_etapa5.py", "--no-report", "--paths", "100"], check=False)
    tf_fast = CFG["market"].get("tf_fast", "4h")
    tf_slow = CFG["market"].get("tf_slow", "1day")

    # Para mantener 6 llamadas API por escaneo (3 pares x 2 temporalidades),
    # no se consulta USD/MXN en vivo aqui. Se usa el fallback del config.
    usdmxn, fx_live = data.usd_mxn()
    print("[info] USD/MXN MT5 XM = " + str(usdmxn) + (" (en vivo)" if fx_live else " (fallback)"))

    frames = {}
    for pair in CFG["market"]["pairs"]:
        try:
            d_fast = _hist(pair, tf_fast, int(CFG["market"].get("history_outputsize", 300)))
            d_slow = _hist(pair, tf_slow, int(CFG["market"].get("history_outputsize_slow", 200)))
            frames[pair] = (d_fast, d_slow)
            print(pair + ": cache " + str(len(d_fast)) + " velas " + tf_fast
                  + " / " + str(len(d_slow)) + " velas " + tf_slow)
        except Exception as e:
            print(pair + " ERROR datos: " + str(e))

    for c in simulator.manage_open({p: f[0] for p, f in frames.items()}, usdmxn):
        print(
            "[cierre virtual] " + c["pair"] + " " + c["reason"]
            + " PnL $" + format(c["pnl_mxn"], ".2f") + " MXN"
        )
        notify.send(
            "Cierre virtual " + c["pair"] + " " + c["reason"]
            + " PnL $" + format(c["pnl_mxn"], ".2f") + " MXN"
        )

    eq = simulator.equity()
    print(
        "Mode=" + str(CFG.get("mode")) + " | TF=" + str(tf_fast) + "/" + str(tf_slow)
        + " | Equity virtual: $" + format(eq["balance"], ".2f")
        + " MXN | PnL hoy: $" + format(eq["daily_pnl"], ".2f")
    )

    for pair, (d_fast, d_slow) in frames.items():
        sig = strategy.analyze(pair, d_fast, d_slow, tf_fast, tf_slow)

        if not d_fast.empty:
            age_h = (
                pd.Timestamp.now(tz="UTC") - d_fast["datetime"].iloc[-1]
            ).total_seconds() / 3600.0
            max_age = float(_TF_MAX_AGE_H.get(tf_fast, 36.0))
            if age_h > max_age:
                sig["blocks"].append("datos viejos o mercado cerrado")

        if sig["direction"] in ("BUY", "SELL") and not sig["blocks"] and CFG.get("strategy", {}).get("use_ml_filter", False):
            prob = predict_win_prob(None, extract_ml_features(sig.get("feats") or sig, sig["direction"]))
            if prob is None:
                sig["blocks"].append("ML activo sin modelo entrenado")
            else:
                sig["reasons"].append("ML_prob=" + format(prob * 100.0, ".1f") + "%")
                if prob < float(CFG["strategy"].get("ml_min_prob", 0.48)):
                    sig["blocks"].append("filtro IA probabilidad baja (" + format(prob * 100.0, ".1f") + "%)")

        if sig["direction"] in ("BUY", "SELL") and not sig["blocks"]:
            blocked_news, news_msg = check_news_block(pair, minutes_before=60, minutes_after=30)
            if blocked_news:
                sig["blocks"].append(news_msg)

        if sig["direction"] in ("BUY", "SELL") and not sig["blocks"]:
            pos = risk.size_position(pair, sig["entry"], sig["sl"], eq["balance"], usdmxn)

            if not pos["ok"]:
                sig["blocks"].append(pos["reason"])
            else:
                sig.update(
                    lot=pos["lot"],
                    risk_mxn=pos["risk_mxn"],
                    margin_mxn=pos["margin_mxn"]
                )

                so = risk.stopout_pips(
                    pair, pos["lot"], sig["entry"],
                    eq["balance"], pos["margin_mxn"], usdmxn
                )

                if so <= 0 or pos["sl_pips"] > 0.25 * so:
                    sig["blocks"].append("SL demasiado cerca del stop-out")
                else:
                    sig["blocks"] += simulator.can_open(pair, pos["margin_mxn"])
                    open_p = [t["pair"] for t in db.open_trades()]
                    corr_blk, corr_val, corr_other = risk.check_correlation(pair, open_p, frames)
                    if corr_blk:
                        sig["blocks"].append(f"alta correlacion con {corr_other} (r={corr_val:.2f})")

        actionable = sig["direction"] in ("BUY", "SELL") and not sig["blocks"]
        status = (
            "ACTIONABLE" if actionable
            else ("WAIT" if sig["direction"] == "WAIT" else "BLOCKED")
        )

        sid = db.insert_signal(
            pair=pair,
            direction=sig["direction"],
            score=sig["score"],
            entry=sig.get("entry"),
            sl=sig.get("sl"),
            tp1=sig.get("tp1"),
            tp2=sig.get("tp2"),
            rr=sig.get("rr"),
            lot=sig.get("lot"),
            risk_mxn=sig.get("risk_mxn"),
            margin_mxn=sig.get("margin_mxn"),
            status=status,
            reasons=" | ".join(sig["reasons"]),
            blocked=" | ".join(sig["blocks"]),
            tf_fast=sig.get("fast_label"),
            tf_slow=sig.get("slow_label")
        )

        if actionable:
            simulator.open_trade(sig, sid)
            b_path, b_lot = export_order_to_mt5(sig, sid, demo_scale=0.01)
            print(f'   [Puente MT5] Orden exportada ({b_lot} lotes Demo) -> {b_path}')
            msg = (
                sig["direction"] + " " + pair + " score " + str(sig["score"])
                + " | TF " + str(sig.get("fast_label")) + "/" + str(sig.get("slow_label"))
                + " | Entrada " + format(sig["entry"], ".5f")
                + " SL " + format(sig["sl"], ".5f")
                + " TP1 " + format(sig["tp1"], ".5f")
                + " | Lote " + str(sig["lot"])
                + " Riesgo $" + format(sig["risk_mxn"], ".2f") + " MXN (VIRTUAL)"
            )
            print(msg)
            notify.send(msg)
        else:
            line = (
                pair + " " + sig["direction"] + " score " + str(sig["score"]) + " " + status
                + " | TF " + str(sig.get("fast_label")) + "/" + str(sig.get("slow_label"))
            )
            if sig["blocks"]:
                line += " | " + "; ".join(sig["blocks"])
            print(line)

    print("Escaneo completo. Solo simulacion; feed externo, no cotizaciones XM.")


def main():
    p = argparse.ArgumentParser(description="XM Forex Scanner Final v6.0.0 (solo simulacion)")
    p.add_argument("--once", action="store_true", help="un escaneo")
    p.add_argument("--monitor", action="store_true", help="ciclo continuo")
    a = p.parse_args()

    if a.monitor:
        iv = int(CFG["market"].get("scan_interval_seconds", 14400))
        print("Monitor continuo cada " + str(iv) + " s (Ctrl+C para salir)")
        try:
            while True:
                scan_once()
                time.sleep(iv)
        except KeyboardInterrupt:
            print("Detenido por el usuario.")
    else:
        scan_once()


if __name__ == "__main__":
    main()
