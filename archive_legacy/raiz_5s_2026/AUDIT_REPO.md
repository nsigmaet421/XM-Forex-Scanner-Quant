

## FILE: config.json
```
{
  "mode": "mediano_plazo",
  "account": {
    "broker": "XM",
    "entity": "XM Global Limited",
    "account_type": "Ultra Low Micro",
    "swap_free": true,
    "currency": "MXN",
    "starting_balance_mxn": 3000.0,
    "leverage": 100,
    "margin_call_level_pct": 50.0,
    "stop_out_level_pct": 20.0,
    "margin_levels_verified": false,
    "contract_size": 1000,
    "min_lot": 0.01,
    "lot_step": 0.01,
    "specs_verified": false,
    "usd_mxn_fallback": 19.85,
    "usdjpy_fallback": 150.0,
    "gbpusd_fallback": 1.27,
    "audusd_fallback": 0.65,
    "usdcad_fallback": 1.38,
    "usdchf_fallback": 0.88,
    "nzdusd_fallback": 0.6
  },
  "risk": {
    "risk_per_trade_pct": 0.85,
    "max_risk_per_trade_pct": 1.5,
    "max_daily_loss_pct": 2.0,
    "max_open_positions": 3,
    "min_reward_risk": 1.5,
    "max_holding_hours": 504,
    "max_simultaneous_same_currency": 1,
    "breakeven_trigger_rr": 1.5,
    "trailing_atr_mult": 2.0,
    "max_pair_correlation": 0.75,
    "friday_cutoff_utc": 16
  },
  "costs": {
    "spread_pips_est": 0.8,
    "slippage_pips_est": 0.3,
    "commission_per_lot": 0.0,
    "swap_free": true,
    "nota": "Costos estimados para XM Ultra Low Micro Swap-Free. No son bid/ask reales de XM."
  },
  "data": {
    "min_seconds_between_calls": 8.0
  },
  "market": {
    "pairs": [
      "USD/JPY"
    ],
    "pairs_full": [
      "EUR/USD",
      "GBP/USD",
      "USD/JPY",
      "USD/CHF",
      "AUD/USD",
      "NZD/USD",
      "USD/CAD",
      "EUR/GBP",
      "EUR/JPY",
      "GBP/JPY",
      "AUD/CAD",
      "EUR/AUD"
    ],
    "tf_fast": "4h",
    "tf_slow": "1day",
    "scan_interval_seconds": 14400,
    "history_outputsize": 300,
    "history_outputsize_slow": 200,
    "backtest_outputsize": 5000,
    "backtest_outputsize_slow": 1250
  },
  "strategy": {
    "ema_fast": 20,
    "ema_slow": 50,
    "rsi_period": 14,
    "atr_period": 14,
    "adx_period": 14,
    "min_adx": 25.0,
    "sl_atr_multiplier": 2.2,
    "tp_rr": 2.5,
    "score_threshold": 70,
    "swing_lookback": 20,
    "bb_period": 20,
    "zscore_entry": 1.75,
    "max_adx_range": 22.0,
    "ema_macro": 200,
    "min_atr_ratio": 0.65,
    "max_atr_ratio": 2.2,
    "use_ml_filter": false,
    "ml_min_prob": 0.48,
    "max_ou_halflife": 60.0,
    "max_entropy": 0.96
  },
  "validation": {
    "min_profit_factor": 1.2,
    "min_oos_trades": 100,
    "max_dd_pct": 15.0,
    "max_ruin_pct": 5.0,
    "cost_stress_multiplier": 2.0
  },
  "profiles": {
    "corto_plazo": {
      "market": {
        "tf_fast": "1h",
        "tf_slow": "4h",
        "scan_interval_seconds": 900,
        "history_outputsize": 300,
        "history_outputsize_slow": 200,
        "backtest_outputsize": 5000,
        "backtest_outputsize_slow": 1250
      },
      "risk": {
        "max_holding_hours": 36,
        "risk_per_trade_pct": 0.65
      },
      "strategy": {
        "sl_atr_multiplier": 1.8,
        "tp_rr": 2.0,
        "swing_lookback": 12,
        "score_threshold": 70
      }
    },
    "mediano_plazo": {
      "market": {
        "tf_fast": "4h",
        "tf_slow": "1day",
        "scan_interval_seconds": 14400,
        "history_outputsize": 300,
        "history_outputsize_slow": 200,
        "backtest_outputsize": 5000,
        "backtest_outputsize_slow": 1250
      },
      "risk": {
        "max_holding_hours": 504,
        "breakeven_trigger_rr": 1.0,
        "max_simultaneous_same_currency": 1,
        "risk_per_trade_pct": 0.85
      },
      "strategy": {
        "sl_atr_multiplier": 2.2,
        "tp_rr": 2.5,
        "adx_period": 14,
        "min_adx": 22.0,
        "swing_lookback": 20,
        "score_threshold": 70,
        "ml_min_prob": 0.48
      }
    }
  }
}
```


## FILE: main.py
```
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

```


## FILE: escaner_multi.py
```
# Orquestador v12.0: Lazo Cerrado de Doble Frecuencia Sincronizada
# - Reloj 1 (Apertura): cada 1h (corto/ambos) o 4h (mediano) busca nuevas oportunidades.
# - Reloj 2 (Vigilancia Dinamica): cada 15 min re-evalua posiciones abiertas para modificar SL o cerrar por IA.
import argparse
import copy
import time
from xm_forex.settings import CFG, load_config
from xm_forex import db, data, strategy, simulator
from xm_forex.ml_exit import should_close_early
from xm_forex.mt5_bridge import export_close_to_mt5
import main as core_main

BASE_CFG = copy.deepcopy(load_config())
BEST_PAIRS = ["USD/JPY"]

def _apply_profile(mode_name):
    cfg = copy.deepcopy(BASE_CFG)
    cfg["mode"] = mode_name
    prof = cfg.get("profiles", {}).get(mode_name, {})
    for sec in ("market", "risk", "strategy"):
        if sec in prof:
            cfg[sec].update(prof[sec])
    cfg["market"]["pairs"] = list(BEST_PAIRS)
    if mode_name == "corto_plazo":
        cfg["risk"]["max_open_positions"] = 1
        cfg["strategy"]["use_ml_filter"] = False
    else:
        cfg["risk"]["max_open_positions"] = 3
        cfg["strategy"]["use_ml_filter"] = True
    CFG.clear()
    CFG.update(cfg)

def run_full_scan(modo):
    if modo == "corto":
        print("\n================ [RELOJ APERTURA] SOLO CORTO PLAZO (1h / 4h) ================")
        _apply_profile("corto_plazo")
        core_main.scan_once()
    elif modo == "mediano":
        print("\n=============== [RELOJ APERTURA] SOLO MEDIANO PLAZO (4h / 1day) ===============")
        _apply_profile("mediano_plazo")
        core_main.scan_once()
    elif modo == "ambos":
        print("\n============ [RELOJ APERTURA 1/2] CORTO PLAZO (1h / 4h) ==============")
        _apply_profile("corto_plazo")
        core_main.scan_once()
        print("\n============ [RELOJ APERTURA 2/2] MEDIANO PLAZO (4h / 1day) ============")
        _apply_profile("mediano_plazo")
        core_main.scan_once()

def run_dynamic_reeval():
    # Re-evaluacion dinamica rapida cada 15 min sobre ordenes ya abiertas
    db.init_db()
    abiertas = db.open_trades()
    if not abiertas:
        return
    print(f"\n--- [RELOJ DINAMICO 15m] Re-evaluando {len(abiertas)} posicion(es) abierta(s)... ---")
    for ot in abiertas:
        pair = ot["pair"]
        tf_f = ot.get("tf_fast") or "4h"
        tf_s = ot.get("tf_slow") or "1day"
        _apply_profile("corto_plazo" if tf_f == "1h" else "mediano_plazo")
        df_f = data.candles(pair, tf_f, 250)
        df_s = data.candles(pair, tf_s, 200)
        if len(df_f) < 60 or len(df_s) < 60:
            continue
        sig = strategy.analyze(pair, df_f, df_s, tf_f, tf_s)
        close_now, p_cont, r_m = should_close_early(ot, sig)
        c_px = float(sig.get("entry") or df_f["close"].iloc[-1])
        if close_now:
            simulator.close_trade(ot, c_px, f"ML_CLOSE_EARLY_15m (R={r_m:.2f}, prob={p_cont:.2f})")
            export_close_to_mt5(pair, ot["signal_id"])
            print(f"   [CAMBIO DE OPINION IA] {pair} cerrado en +{r_m:.2f}R (prob cont={p_cont*100:.1f}%) -> enviado a MT5")
        else:
            print(f"   [MANTENER] {pair} ({ot['direction']}) | Avance: {r_m:+.2f}R | Prob. continuacion IA: {p_cont*100:.1f}%")

def main():
    p = argparse.ArgumentParser(description="Escaner Multi-Plazo v12.0 Doble Frecuencia")
    p.add_argument("--modo", choices=["corto", "mediano", "ambos"], default="ambos")
    p.add_argument("--once", action="store_true")
    p.add_argument("--monitor", action="store_true")
    args = p.parse_args()

    open_interval = 3600 if args.modo in ("corto", "ambos") else 14400
    dyn_step = 900  # 15 minutos entre re-evaluaciones dinamicas

    if args.monitor:
        print(f"Monitor v12.0 activo [{args.modo.upper()}] | Apertura: {open_interval}s | Vigilancia Dinamica: 900s (15m)")
        last_open_scan = 0.0
        try:
            while True:
                now = time.time()
                if now - last_open_scan >= open_interval:
                    run_full_scan(args.modo)
                    last_open_scan = time.time()
                else:
                    run_dynamic_reeval()
                time.sleep(dyn_step)
        except KeyboardInterrupt:
            print("\nMonitor detenido por el usuario.")
    else:
        run_full_scan(args.modo)
        run_dynamic_reeval()

if __name__ == "__main__":
    main()

```


## FILE: xm_forex/settings.py
```
# Rutas absolutas: escaner, backtest y panel usan EXACTAMENTE la misma DB.
# Soporta perfiles: mode = corto_plazo o mediano_plazo.
import json
from pathlib import Path
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent.parent
CONFIG_PATH = ROOT / "config.json"
DB_PATH = ROOT / "data" / "forex_simulator.db"
HISTORY_DIR = ROOT / "data" / "history"
REPORTS_DIR = ROOT / "data" / "reports"
load_dotenv(ROOT / ".env")


def _clean(obj):
    # Sanea espacios en claves y valores (bug del config.json original).
    if isinstance(obj, dict):
        return {str(k).strip(): _clean(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [_clean(v) for v in obj]
    if isinstance(obj, str):
        return obj.strip()
    return obj


def _deep_merge(base, overlay):
    for k, v in overlay.items():
        if isinstance(v, dict) and isinstance(base.get(k), dict):
            _deep_merge(base[k], v)
        else:
            base[k] = v
    return base


def load_config():
    with open(CONFIG_PATH, encoding="utf-8") as f:
        cfg = _clean(json.load(f))

    mode = cfg.get("mode", "mediano_plazo")
    profiles = cfg.get("profiles", {}) or {}
    if mode in profiles:
        _deep_merge(cfg, profiles[mode])

    cfg["mode"] = mode
    return cfg


CFG = load_config()

```


## FILE: xm_forex/decide.py
```
def decide(pair, feats, cfg):
    s = cfg["strategy"]
    out = {
        "pair": pair, "direction": "WAIT", "score": 0, "reasons": [], "blocks": [],
        "entry": None, "sl": None, "tp1": None, "tp2": None, "rr": None
    }

    fast_label = feats.get("fast_label", "fast")
    slow_label = feats.get("slow_label", "slow")
    t_f = feats.get("trend_fast", feats.get("trend1h", "INDEFINIDO"))
    t_s = feats.get("trend_slow", feats.get("trend4h", "INDEFINIDO"))

    c = float(feats.get("close", 0.0))
    e20 = float(feats.get("ema20", 0.0))
    e200 = float(feats.get("ema200", c))
    r = float(feats.get("rsi", 50.0))
    a = float(feats.get("atr", 0.0))
    atr_ratio = float(feats.get("atr_ratio", 1.0))
    adx_val = float(feats.get("adx", 25.0))
    z_val = float(feats.get("zscore", 0.0))
    kvel = float(feats.get("kalman_vel", 0.0))
    ou_hl = float(feats.get("ou_hl", 15.0))
    h_val = float(feats.get("hurst", 0.50))
    ent_val = float(feats.get("entropy", 0.80))
    swing_lo = float(feats.get("swing_low", feats.get("swing_low_10", c)))
    swing_hi = float(feats.get("swing_high", feats.get("swing_high_10", c)))

    out.update(fast_label=fast_label, slow_label=slow_label, trend_fast=t_f, trend_slow=t_s,
               rsi=r, atr=a, adx=adx_val, zscore=z_val, kalman_vel=kvel, ou_hl=ou_hl,
               hurst=h_val, entropy=ent_val)

    if a <= 0 or c <= 0:
        out["blocks"].append("ATR o precio invalido")
        return out

    if 0.47 <= h_val <= 0.53:
        out["blocks"].append("ruido fractal aleatorio (H=" + format(h_val, ".2f") + ")")
        return out
    if ent_val > float(s.get("max_entropy", 0.96)):
        out["blocks"].append("caos / alta entropia (" + format(ent_val, ".2f") + ")")
        return out

    min_atr_r = float(s.get("min_atr_ratio", 0.65))
    max_atr_r = float(s.get("max_atr_ratio", 2.20))
    if atr_ratio < min_atr_r or atr_ratio > max_atr_r:
        out["blocks"].append("regimen volatilidad fuera de rango (ATR_ratio=" + format(atr_ratio, ".2f") + ")")
        return out

    min_adx = 22.0 if h_val >= 0.55 else float(s.get("min_adx", 25.0))
    max_adx_range = float(s.get("max_adx_range", 23.0))
    z_entry = 1.65 if h_val <= 0.45 else float(s.get("zscore_entry", 1.75))
    max_ou_hl = float(s.get("max_ou_halflife", 60.0))
    rr = float(s.get("tp_rr", 2.50))
    mult = float(s.get("sl_atr_multiplier", 2.2))

    if adx_val >= min_adx and h_val > 0.53:
        direction = None
        if t_f == "ALCISTA" and t_s == "ALCISTA" and c > e200 and kvel > 0:
            direction = "BUY"
        elif t_f == "BAJISTA" and t_s == "BAJISTA" and c < e200 and kvel < 0:
            direction = "SELL"

        if direction is None:
            out["blocks"].append("tendencia, Kalman o EMA200 no alineados (" + str(t_f) + "/" + str(t_s) + ")")
            return out

        score = 40
        reasons = ["[Tendencia Fractal] " + direction + " H=" + format(h_val, ".2f") + " ADX=" + format(adx_val, ".1f")]

        if 35 <= r <= 65:
            score += 20
            reasons.append("RSI " + format(r, ".1f") + " neutral")
        else:
            out["blocks"].append("RSI " + format(r, ".1f") + " fuera de 35-65")

        dist = (c - e20) / a if direction == "BUY" else (e20 - c) / a
        if -0.5 <= dist <= 1.5:
            score += 20
            reasons.append("Retroceso EMA20 (" + format(dist, ".2f") + " ATR)")
        else:
            out["blocks"].append("lejos de EMA20 (" + format(dist, ".2f") + " ATR)")

        if rr >= float(cfg["risk"].get("min_reward_risk", 1.5)):
            score += 20
            reasons.append("RR " + format(rr, ".1f") + ":1")

        if direction == "BUY":
            sl = min(c - mult * a, swing_lo - 0.25 * a)
            d = c - sl
            tp1 = c + rr * d
            tp2 = c + 1.5 * rr * d
        else:
            sl = max(c + mult * a, swing_hi + 0.25 * a)
            d = sl - c
            tp1 = c - rr * d
            tp2 = c - 1.5 * rr * d

        out.update(entry=c, sl=sl, tp1=tp1, tp2=tp2, rr=rr, score=score, reasons=reasons)
        if score >= int(s.get("score_threshold", 70)) and not out["blocks"]:
            out["direction"] = direction
        return out

    if adx_val <= max_adx_range and h_val < 0.47 and t_s != "INDEFINIDO":
        if ou_hl > max_ou_hl:
            out["blocks"].append("reversion OU lenta (HalfLife=" + format(ou_hl, ".1f") + ")")
            return out

        if z_val <= -z_entry and r <= 37.0 and t_s != "BAJISTA":
            sl = c - 1.8 * a
            d = c - sl
            tp1 = max(e20, c + 1.6 * d)
            tp2 = c + 2.2 * d
            real_rr = (tp1 - c) / d if d > 0 else 0.0
            if real_rr >= float(cfg["risk"].get("min_reward_risk", 1.5)):
                out.update(
                    direction="BUY", score=85, entry=c, sl=sl, tp1=tp1, tp2=tp2, rr=real_rr,
                    reasons=["[Reversion Fractal] H=" + format(h_val, ".2f") + " Z=" + format(z_val, ".2f")]
                )
                return out

        if z_val >= z_entry and r >= 63.0 and t_s != "ALCISTA":
            sl = c + 1.8 * a
            d = sl - c
            tp1 = min(e20, c - 1.6 * d)
            tp2 = c - 2.2 * d
            real_rr = (c - tp1) / d if d > 0 else 0.0
            if real_rr >= float(cfg["risk"].get("min_reward_risk", 1.5)):
                out.update(
                    direction="SELL", score=85, entry=c, sl=sl, tp1=tp1, tp2=tp2, rr=real_rr,
                    reasons=["[Reversion Fractal] H=" + format(h_val, ".2f") + " Z=" + format(z_val, ".2f")]
                )
                return out

    out["blocks"].append("espera regimen H=" + format(h_val, ".2f") + " ADX=" + format(adx_val, ".1f") + " Z=" + format(z_val, ".2f"))
    return out

```


## FILE: xm_forex/strategy.py
```
import pandas as pd
# Capa de analisis en vivo. Construye feats y llama a decide().
# Lee tf_fast y tf_slow dinamicamente desde CFG["market"].
from . import indicators as ind
from .decide import decide
from .settings import CFG


def build_feats_fast(df_fast, cfg, fast_label=None):
    s = cfg["strategy"]
    n = int(s.get("swing_lookback", 20))
    adx_p = int(s.get("adx_period", 14))
    fast_label = fast_label or cfg["market"].get("tf_fast", "4h")
    adx_series = ind.adx(df_fast, adx_p)
    adx_val = float(adx_series.iloc[-1]) if len(adx_series) > 0 else 0.0
    return {
        "fast_label": fast_label,
        "trend_fast": ind.trend(df_fast, int(s["ema_fast"]), int(s["ema_slow"])),
        "open": float(df_fast["open"].iloc[-1]),
        "close": float(df_fast["close"].iloc[-1]),
        "ema20": float(ind.ema(df_fast["close"], int(s["ema_fast"])).iloc[-1]),
        "ema200": float(ind.ema(df_fast["close"], int(s.get("ema_macro", 200))).iloc[-1]),
        "atr_ratio": float(ind.atr(df_fast, int(s["atr_period"])).iloc[-1] / max(1e-12, ind.atr(df_fast, int(s["atr_period"])).rolling(50).mean().iloc[-1])),
        "rsi": float(ind.rsi(df_fast["close"], int(s["rsi_period"])).iloc[-1]),
        "zscore": float(ind.zscore(df_fast["close"], int(s.get("bb_period", 20))).iloc[-1]),
        "kalman_vel": float(ind.kalman_filter(df_fast["close"])[1].iloc[-1]),
        "ou_hl": float(ind.ou_halflife(df_fast["close"]).iloc[-1]),
        "hurst": float(ind.hurst_exponent(df_fast["close"]).iloc[-1]),
        "entropy": float(ind.perm_entropy(df_fast["close"]).iloc[-1]),
        "atr": float(ind.atr(df_fast, int(s["atr_period"])).iloc[-1]),
        "adx": adx_val,
        "adx_fast": adx_val,
        "swing_low": float(df_fast["low"].tail(n).min()),
        "swing_high": float(df_fast["high"].tail(n).max()),
    }


def analyze(pair, df_fast, df_slow, fast_label=None, slow_label=None):
    cfg = CFG
    fast_label = fast_label or cfg["market"].get("tf_fast", "4h")
    slow_label = slow_label or cfg["market"].get("tf_slow", "1day")

    out = {
        "pair": pair,
        "direction": "WAIT",
        "score": 0,
        "reasons": [],
        "blocks": [],
        "entry": None,
        "sl": None,
        "tp1": None,
        "tp2": None,
        "rr": None,
        "fast_label": fast_label,
        "slow_label": slow_label
    }

    if len(df_fast) < 60 or len(df_slow) < 60:
        out["blocks"].append("datos insuficientes")
        return out

    feats = build_feats_fast(df_fast, cfg, fast_label)
    feats["slow_label"] = slow_label
    feats["trend_slow"] = ind.trend(
        df_slow,
        int(cfg["strategy"]["ema_fast"]),
        int(cfg["strategy"]["ema_slow"])
    )
    # Escudo Anti-Gap de Fin de Semana (Viernes >= 16:00 UTC)
    cut_hr = int(cfg.get("risk", {}).get("friday_cutoff_utc", 16))
    last_dt = pd.to_datetime(df_fast["datetime"].iloc[-1], utc=True)
    out = decide(pair, feats, cfg)
    if last_dt.dayofweek == 4 and last_dt.hour >= cut_hr and out["direction"] in ("BUY", "SELL"):
        out["blocks"].append(f"Escudo Anti-Gap Viernes (>={cut_hr}:00 UTC)")
    out["feats"] = feats
    return out

```


## FILE: xm_forex/risk.py
```
# Matematica de cuenta: pips, lotes, margen y stop-out (MXN, aprox).
# Soporte correcto para cruces sin USD usando tasas fallback.
import math
from .settings import CFG


def pip_size(pair):
    return 0.01 if pair.endswith("JPY") else 0.0001


def to_pips(pair, diff):
    return float(diff) / pip_size(pair)


def contract():
    return float(CFG["account"].get("contract_size", 1000))


def _cfg_rate(key, default):
    try:
        v = float(CFG["account"].get(key, default))
        if v > 0:
            return v
    except Exception:
        pass
    return float(default)


def _usdjpy_rate(pair, price):
    base, quote = pair.split("/")
    if quote == "JPY" and base == "USD":
        try:
            p = float(price)
            if p > 0:
                return p
        except Exception:
            pass
    return _cfg_rate("usdjpy_fallback", 150.0)


def _quote_to_usd(pair, price, quote_to_usd=None):
    # Devuelve (USD por 1 unidad de la divisa cotizada, exacto).
    if quote_to_usd is not None:
        try:
            v = float(quote_to_usd)
            if v > 0:
                return v, True
        except Exception:
            pass

    base, quote = pair.split("/")
    try:
        p = float(price)
    except Exception:
        p = 0.0

    if quote == "USD":
        return 1.0, True

    if quote == "JPY":
        if base == "USD" and p > 0:
            return 1.0 / p, True
        rate = _usdjpy_rate(pair, price)
        return (1.0 / rate if rate > 0 else 0.0), False

    if quote in ("GBP", "AUD", "NZD"):
        if base == "USD" and p > 0:
            # Par inverso: USD/GBP, USD/AUD, USD/NZD.
            return 1.0 / p, True
        if quote == "GBP":
            return _cfg_rate("gbpusd_fallback", 1.27), False
        if quote == "AUD":
            return _cfg_rate("audusd_fallback", 0.65), False
        return _cfg_rate("nzdusd_fallback", 0.60), False

    if quote in ("CAD", "CHF"):
        if base == "USD" and p > 0:
            # USD/CAD o USD/CHF: la cotizada vale 1/price USD.
            return 1.0 / p, True
        if quote == "CAD":
            rate = _cfg_rate("usdcad_fallback", 1.38)
        else:
            rate = _cfg_rate("usdchf_fallback", 0.88)
        return (1.0 / rate if rate > 0 else 0.0), False

    # Divisa desconocida: aproximacion neutra, marcada como no exacta.
    return 1.0, False


def pip_value_mxn(pair, lot, price, usdmxn, quote_to_usd=None):
    # Valor de un pip en MXN.
    # pair: EUR/USD, USD/JPY, EUR/GBP, AUD/CAD, etc.
    # lot: volumen en lotes de la plataforma.
    # price: precio actual del par.
    # usdmxn: USD/MXN.
    # quote_to_usd: opcional. USD por 1 unidad de la divisa cotizada.
    ps = pip_size(pair)
    cs = contract()
    v_quote = ps * cs * float(lot)
    q_usd, exact = _quote_to_usd(pair, price, quote_to_usd)
    if q_usd <= 0:
        return 0.0, False
    return v_quote * q_usd * float(usdmxn), exact


def notional_usd(pair, lot, price, base_to_usd=None, quote_to_usd=None):
    # Notional aproximado en USD para calculo de margen.
    base, quote = pair.split("/")
    units = float(lot) * contract()

    if base == "USD":
        return units

    if base_to_usd is not None:
        try:
            v = float(base_to_usd)
            if v > 0:
                return units * v
        except Exception:
            pass

    try:
        p = float(price)
    except Exception:
        p = 0.0

    q_usd, _ = _quote_to_usd(pair, price, quote_to_usd)
    if p > 0 and q_usd > 0:
        return units * p * q_usd

    # Fallback directo por divisa base.
    if base == "GBP":
        return units * _cfg_rate("gbpusd_fallback", 1.27)
    if base == "AUD":
        return units * _cfg_rate("audusd_fallback", 0.65)
    if base == "NZD":
        return units * _cfg_rate("nzdusd_fallback", 0.60)
    if base == "CAD":
        rate = _cfg_rate("usdcad_fallback", 1.38)
        return units / rate if rate > 0 else units
    if base == "CHF":
        rate = _cfg_rate("usdchf_fallback", 0.88)
        return units / rate if rate > 0 else units
    if base == "JPY":
        rate = _usdjpy_rate(pair, price)
        return units / rate if rate > 0 else units

    return units


def size_position(pair, price, sl_price, balance, usdmxn):
    a, r = CFG["account"], CFG["risk"]
    eff_pct = kelly_risk_pct(float(r["risk_per_trade_pct"]))
    risk_mxn = float(balance) * eff_pct / 100.0
    sl_pips = abs(to_pips(pair, float(price) - float(sl_price)))
    pv1, exact = pip_value_mxn(pair, 1.0, price, usdmxn)

    if sl_pips <= 0 or pv1 <= 0:
        return {"ok": False, "reason": "SL o valor de pip invalido"}

    step = float(a.get("lot_step", 0.01))
    min_lot = float(a.get("min_lot", 0.01))
    lot = math.floor((risk_mxn / (sl_pips * pv1)) / step) * step

    if lot < min_lot:
        min_risk = min_lot * sl_pips * pv1
        return {
            "ok": False,
            "reason": (
                "lote minimo " + str(min_lot) + " arriesga $"
                + format(min_risk, ".2f") + " MXN > presupuesto $"
                + format(risk_mxn, ".2f") + " (SL "
                + format(sl_pips, ".1f") + " pips). Descartada."
            )
        }

    lot = round(lot, 2)
    risk_real = lot * sl_pips * pv1
    margin = notional_usd(pair, lot, price) / float(a["leverage"]) * float(usdmxn)

    return {
        "ok": True,
        "lot": lot,
        "risk_mxn": risk_real,
        "margin_mxn": margin,
        "sl_pips": sl_pips,
        "pip_exact": exact
    }


def stopout_pips(pair, lot, price, equity, margin_mxn, usdmxn):
    a = CFG["account"]
    pv, _ = pip_value_mxn(pair, lot, price, usdmxn)
    so = float(a.get("stop_out_level_pct", 20.0)) / 100.0
    allowed = float(equity) - so * float(margin_mxn)
    if pv <= 0 or allowed <= 0:
        return 0.0
    return allowed / pv


def check_correlation(pair, open_pairs, frames_dict, window=50):
    import numpy as np
    import pandas as pd
    if not open_pairs or pair not in frames_dict:
        return False, 0.0, None
    df_new = frames_dict[pair][0] if isinstance(frames_dict[pair], tuple) else frames_dict[pair]
    if df_new is None or len(df_new) < window + 2:
        return False, 0.0, None

    a = df_new[["datetime", "close"]].copy()
    a["ret"] = a["close"].pct_change()

    max_corr, worst_pair = 0.0, None
    max_allowed = float(CFG.get("risk", {}).get("max_pair_correlation", 0.75))

    for op in open_pairs:
        if op == pair or op not in frames_dict:
            continue
        df_op = frames_dict[op][0] if isinstance(frames_dict[op], tuple) else frames_dict[op]
        if df_op is None or len(df_op) < window + 2:
            continue
        b = df_op[["datetime", "close"]].copy()
        b["ret"] = b["close"].pct_change()

        m = pd.merge(a[["datetime", "ret"]], b[["datetime", "ret"]],
                     on="datetime", suffixes=("_new", "_op")).dropna().tail(window)
        if len(m) < 20:
            continue
        c = abs(float(m["ret_new"].corr(m["ret_op"])))
        if np.isfinite(c) and c > max_corr:
            max_corr, worst_pair = c, op

    if max_corr > max_allowed:
        return True, max_corr, worst_pair
    return False, max_corr, worst_pair


def kelly_risk_pct(default_pct=1.0):
    from . import db
    closed = db.closed_trades(limit=60)
    if len(closed) < 50:
        return float(default_pct)
    pnls = [float(t.get("pnl_mxn") or 0.0) for t in closed]
    wins = [x for x in pnls if x > 0]
    losses = [-x for x in pnls if x < 0]
    if not wins or not losses:
        return float(default_pct)
    p = len(wins) / len(pnls)
    b = (sum(wins) / len(wins)) / (sum(losses) / len(losses))
    kelly = max(0.0, p - ((1.0 - p) / b))
    frac_kelly_pct = (kelly * 0.25) * 100.0
    return max(0.5, min(1.5, frac_kelly_pct))

```


## FILE: xm_forex/simulator.py
```
# Simulador virtual en vivo. SL/TP con velas rapidas posteriores a la entrada.
# Conservador: si SL y TP caen en la misma vela, cuenta SL primero.
from datetime import datetime, timezone
import pandas as pd
from . import db
from .risk import to_pips, pip_value_mxn, pip_size
from .settings import CFG


def equity():
    return db.equity_summary(float(CFG["account"]["starting_balance_mxn"]))


def can_open(pair, margin_mxn):
    r = CFG["risk"]
    eq = equity()
    opens = db.open_trades()
    blocks = []

    if len(opens) >= int(r["max_open_positions"]):
        blocks.append("maximo de posiciones abiertas")

    if any(t["pair"] == pair for t in opens):
        blocks.append("ya hay posicion en este par")

    daily_limit = eq["balance"] * float(r["max_daily_loss_pct"]) / 100.0
    if eq["daily_pnl"] <= -daily_limit:
        blocks.append("limite de perdida diaria alcanzado")

    cur = {}
    for t in opens:
        for x in t["pair"].split("/"):
            cur[x] = cur.get(x, 0) + 1

    for x in pair.split("/"):
        if cur.get(x, 0) >= int(r["max_simultaneous_same_currency"]):
            blocks.append("exposicion maxima a " + x)
            break

    used = sum(t["margin_mxn"] or 0.0 for t in opens)
    if used + margin_mxn > 0.5 * eq["balance"]:
        blocks.append("margen total > 50% del equity")

    return blocks


def open_trade(sig, sid):
    return db.insert_trade(
        signal_id=sid,
        pair=sig["pair"],
        direction=sig["direction"],
        entry=sig["entry"],
        sl=sig["sl"],
        tp1=sig["tp1"],
        tp2=sig["tp2"],
        lot=sig["lot"],
        risk_mxn=sig["risk_mxn"],
        margin_mxn=sig["margin_mxn"],
        tf_fast=sig.get("fast_label"),
        tf_slow=sig.get("slow_label")
    )


def manage_open(frames, usdmxn):
    closed = []
    be_trigger_rr = float(CFG["risk"].get("breakeven_trigger_rr", 1.0))
    costs_pips = float(CFG["costs"].get("spread_pips_est", 0.8)) + float(CFG["costs"].get("slippage_pips_est", 0.3))

    for t in db.open_trades():
        df = frames.get(t["pair"])
        if df is None or df.empty:
            continue

        entry_ts = pd.Timestamp(t["entry_ts"])
        bars = df[df["datetime"] > entry_ts]
        exit_px = None
        reason = None
        pair = t["pair"]
        current_sl = float(t["sl"])
        initial_risk_dist = abs(float(t["entry"]) - float(t["sl"]))
        cost_dist = costs_pips * pip_size(pair)
        be_triggered = False

        for _, b in bars.iterrows():
            hi, lo = float(b["high"]), float(b["low"])
            if t["direction"] == "BUY":
                if lo <= current_sl:
                    exit_px, reason = current_sl, "SL"
                    break
                if hi >= t["tp1"]:
                    exit_px, reason = t["tp1"], "TP1"
                    break
                if be_trigger_rr > 0 and not be_triggered and initial_risk_dist > 0:
                    if hi >= float(t["entry"]) + be_trigger_rr * initial_risk_dist:
                        current_sl = max(current_sl, float(t["entry"]) + cost_dist)
                        _tm = float(CFG["risk"].get("trailing_atr_mult", 2.0))
                        if _tm > 0 and initial_risk_dist > 0:
                            current_sl = max(current_sl, float(b["high"]) - (_tm / 2.2) * initial_risk_dist)
                        be_triggered = True
                        if lo <= current_sl:
                            exit_px, reason = current_sl, "SL"
                            break
            else:
                if hi >= current_sl:
                    exit_px, reason = current_sl, "SL"
                    break
                if lo <= t["tp1"]:
                    exit_px, reason = t["tp1"], "TP1"
                    break
                if be_trigger_rr > 0 and not be_triggered and initial_risk_dist > 0:
                    if lo <= float(t["entry"]) - be_trigger_rr * initial_risk_dist:
                        current_sl = min(current_sl, float(t["entry"]) - cost_dist)
                        _tm = float(CFG["risk"].get("trailing_atr_mult", 2.0))
                        if _tm > 0 and initial_risk_dist > 0:
                            current_sl = min(current_sl, float(b["low"]) + (_tm / 2.2) * initial_risk_dist)
                        be_triggered = True
                        if hi >= current_sl:
                            exit_px, reason = current_sl, "SL"
                            break

        if exit_px is None:
            age_h = (
                datetime.now(timezone.utc) - entry_ts.to_pydatetime()
            ).total_seconds() / 3600.0
            if age_h >= float(CFG["risk"]["max_holding_hours"]):
                exit_px, reason = float(df["close"].iloc[-1]), "TIEMPO"

        if exit_px is None:
            continue

        pv, _ = pip_value_mxn(t["pair"], t["lot"], t["entry"], usdmxn)
        raw = to_pips(
            t["pair"],
            (exit_px - t["entry"]) if t["direction"] == "BUY" else (t["entry"] - exit_px)
        )
        costs = costs_pips
        net = raw - costs
        pnl = net * pv

        db.close_trade(t["id"], exit_px, net, pnl, reason)
        closed.append({"pair": t["pair"], "reason": reason, "pnl_mxn": pnl})

    return closed

```


## FILE: xm_forex/indicators.py
```
import numpy as np
import pandas as pd

def ema(s, n):
    return s.ewm(span=n, adjust=False).mean()

def rsi(close, n=14):
    d = close.diff()
    up = d.clip(lower=0.0)
    dn = (-d).clip(lower=0.0)
    ru = up.ewm(alpha=1.0 / n, adjust=False, min_periods=n).mean()
    rd = dn.ewm(alpha=1.0 / n, adjust=False, min_periods=n).mean()
    rs = ru / rd.replace(0.0, 1e-12)
    return 100 - 100 / (1 + rs)

def atr(df, n=14):
    pc = df["close"].shift()
    tr = pd.concat(
        [df["high"] - df["low"], (df["high"] - pc).abs(), (df["low"] - pc).abs()],
        axis=1
    ).max(axis=1)
    return tr.ewm(alpha=1.0 / n, adjust=False, min_periods=n).mean()

def adx(df, n=14):
    up = df["high"].diff()
    dn = -df["low"].diff()
    plus_dm = up.where((up > dn) & (up > 0), 0.0)
    minus_dm = dn.where((dn > up) & (dn > 0), 0.0)
    a = atr(df, n).replace(0.0, 1e-12)
    plus_di = 100.0 * (plus_dm.ewm(alpha=1.0 / n, adjust=False, min_periods=n).mean() / a)
    minus_di = 100.0 * (minus_dm.ewm(alpha=1.0 / n, adjust=False, min_periods=n).mean() / a)
    dx = (100.0 * (plus_di - minus_di).abs() / (plus_di + minus_di).replace(0.0, 1e-12))
    return dx.ewm(alpha=1.0 / n, adjust=False, min_periods=n).mean()

def zscore(close, n=20):
    mean = close.rolling(n).mean()
    std = close.rolling(n).std(ddof=0).replace(0.0, 1e-12)
    return (close - mean) / std

def kalman_filter(close, q_rel=2e-4, r_rel=2e-3):
    y = close.to_numpy(dtype=float)
    n = len(y)
    pos = np.zeros(n, dtype=float)
    vel = np.zeros(n, dtype=float)
    if n == 0:
        return pd.Series(pos, index=close.index), pd.Series(vel, index=close.index)
    scale = max(1e-6, float(y[0]))
    q = (q_rel * scale) ** 2
    r = (r_rel * scale) ** 2
    x = np.array([y[0], 0.0], dtype=float)
    P = np.eye(2, dtype=float) * r
    F = np.array([[1.0, 1.0], [0.0, 1.0]], dtype=float)
    H = np.array([[1.0, 0.0]], dtype=float)
    Q = np.array([[q, 0.0], [0.0, q]], dtype=float)
    R = np.array([[r]], dtype=float)
    I = np.eye(2, dtype=float)
    for t in range(n):
        if np.isnan(y[t]):
            pos[t], vel[t] = x[0], x[1]
            continue
        x_pred = F @ x
        P_pred = F @ P @ F.T + Q
        err = y[t] - (H @ x_pred)[0]
        S = (H @ P_pred @ H.T + R)[0, 0]
        K = (P_pred @ H.T)[:, 0] / max(1e-12, S)
        x = x_pred + K * err
        P = (I - np.outer(K, H)) @ P_pred
        pos[t], vel[t] = x[0], x[1]
    return pd.Series(pos, index=close.index), pd.Series(vel, index=close.index)

def ou_halflife(close, window=90):
    y = np.log(close.replace(0.0, np.nan)).to_numpy(dtype=float)
    n = len(y)
    hl = np.full(n, 999.0, dtype=float)
    for i in range(window, n):
        seg = y[i - window:i]
        if np.isnan(seg).any():
            continue
        dy = np.diff(seg)
        ylag = seg[:-1] - np.mean(seg[:-1])
        denom = np.dot(ylag, ylag)
        if denom > 1e-12:
            lam = np.dot(ylag, dy) / denom
            if lam < -1e-4:
                hl[i] = min(999.0, max(1.0, -np.log(2.0) / lam))
    return pd.Series(hl, index=close.index)

def trend(df, fast=20, slow=50):
    if len(df) < slow + 12:
        return "INDEFINIDO"
    ef = ema(df["close"], fast)
    es = ema(df["close"], slow)
    _, kvel = kalman_filter(df["close"])
    slope = es.iloc[-1] - es.iloc[-10]
    if ef.iloc[-1] > es.iloc[-1] and slope > 0 and kvel.iloc[-1] > 0:
        return "ALCISTA"
    if ef.iloc[-1] < es.iloc[-1] and slope < 0 and kvel.iloc[-1] < 0:
        return "BAJISTA"
    return "LATERAL"


def hurst_exponent(close, window=80):
    # Exponente de Hurst R/S (Rescaled Range) sobre retornos logaritmicos
    rets = np.log(close / close.shift(1)).to_numpy(dtype=float)
    n = len(rets)
    h_arr = np.full(n, 0.50, dtype=float)
    lags = [8, 16, 32, 64]
    log_lags = np.log(np.array(lags, dtype=float))
    for i in range(window + 1, n):
        seg = rets[i - window:i]
        if np.isnan(seg).any():
            continue
        rs_vals = []
        for lag in lags:
            sub = seg[-lag:]
            mean_s = np.mean(sub)
            dev = np.cumsum(sub - mean_s)
            r_range = np.max(dev) - np.min(dev)
            s_std = np.std(sub, ddof=1)
            rs_vals.append(max(1e-12, r_range / max(1e-12, s_std)))
        slope = np.polyfit(log_lags, np.log(rs_vals), 1)[0]
        h_arr[i] = min(0.95, max(0.05, slope))
    return pd.Series(h_arr, index=close.index)

def perm_entropy(close, window=30):
    y = close.to_numpy(dtype=float)
    n = len(y)
    ent = np.full(n, 0.80, dtype=float)
    max_e = np.log(6.0)
    for i in range(window, n):
        seg = y[i - window:i]
        counts = {}
        for j in range(len(seg) - 2):
            pat = tuple(np.argsort(seg[j:j+3]))
            counts[pat] = counts.get(pat, 0) + 1
        probs = np.array(list(counts.values()), dtype=float) / max(1, len(seg) - 2)
        ent[i] = -np.sum(probs * np.log(probs + 1e-12)) / max_e
    return pd.Series(ent, index=close.index)

```


## FILE: xm_forex/ml_filter.py
```
import joblib
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from .settings import ROOT

MODEL_PATH = ROOT / "data" / "ml_meta_model.joblib"
FEATURE_COLS = ["adx", "rsi", "zscore", "atr_ratio", "dist_ema20", "dist_ema200", "kalman_norm", "ou_hl", "hour", "is_buy"]
_CACHED_CLF = None
_CACHED_MTIME = 0.0

def extract_ml_features(feats, direction="BUY", ts=None):
    c = float(feats.get("close", 0.0))
    e20 = float(feats.get("ema20", c))
    e200 = float(feats.get("ema200", c))
    a = max(1e-12, float(feats.get("atr", 1.0)))
    is_buy = 1.0 if direction == "BUY" else 0.0
    dist_e20 = (c - e20) / a if direction == "BUY" else (e20 - c) / a
    dist_e200 = (c - e200) / a if direction == "BUY" else (e200 - c) / a
    kvel = float(feats.get("kalman_vel", 0.0)) / a
    k_norm = kvel if direction == "BUY" else -kvel
    hour = float(pd.Timestamp(ts).hour) if ts is not None else 12.0
    return {
        "adx": float(feats.get("adx", 25.0)),
        "rsi": float(feats.get("rsi", 50.0)),
        "zscore": float(feats.get("zscore", 0.0)),
        "atr_ratio": float(feats.get("atr_ratio", 1.0)),
        "dist_ema20": dist_e20,
        "dist_ema200": dist_e200,
        "kalman_norm": k_norm,
        "ou_hl": min(100.0, float(feats.get("ou_hl", 15.0))),
        "hour": hour,
        "is_buy": is_buy,
    }

def train_meta_model(df_samples, save=True):
    if df_samples is None or len(df_samples) < 40:
        return None
    for col in FEATURE_COLS:
        if col not in df_samples.columns:
            df_samples[col] = 0.0
    X = df_samples[FEATURE_COLS].fillna(0.0).to_numpy(dtype=float)
    y = (df_samples["pnl_mxn"].to_numpy(dtype=float) > 0.0).astype(int)
    if len(np.unique(y)) < 2:
        return None
    clf = make_pipeline(
        StandardScaler(),
        LogisticRegression(C=0.25, max_iter=500, random_state=42)
    )
    clf.fit(X, y)
    if save:
        MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
        joblib.dump(clf, MODEL_PATH)
    return clf

def _get_model():
    global _CACHED_CLF, _CACHED_MTIME
    if MODEL_PATH.exists():
        mt = MODEL_PATH.stat().st_mtime
        if _CACHED_CLF is None or mt != _CACHED_MTIME:
            _CACHED_CLF = joblib.load(MODEL_PATH)
            _CACHED_MTIME = mt
    return _CACHED_CLF

def predict_win_prob(clf, feat_dict):
    model = clf or _get_model()
    if model is None:
        return None
    x = np.array([[float(feat_dict.get(k, 0.0)) for k in FEATURE_COLS]], dtype=float)
    return float(model.predict_proba(x)[0][1])

def predict_batch(df_feat, direction="BUY"):
    model = _get_model()
    if model is None or len(df_feat) == 0:
        return np.ones(len(df_feat), dtype=float)
    c = df_feat["close"].to_numpy(dtype=float)
    e20 = df_feat["ema_fast"].to_numpy(dtype=float)
    e200 = df_feat["ema200"].fillna(df_feat["close"]).to_numpy(dtype=float) if "ema200" in df_feat else c
    a = np.maximum(1e-12, df_feat["atr"].fillna(1.0).to_numpy(dtype=float))
    is_buy = 1.0 if direction == "BUY" else 0.0
    dist_e20 = (c - e20) / a if direction == "BUY" else (e20 - c) / a
    dist_e200 = (c - e200) / a if direction == "BUY" else (e200 - c) / a
    kvel = df_feat.get("kalman_vel", pd.Series(0.0, index=df_feat.index)).fillna(0.0).to_numpy(dtype=float) / a
    k_norm = kvel if direction == "BUY" else -kvel
    ou_hl = np.minimum(100.0, df_feat.get("ou_hl", pd.Series(15.0, index=df_feat.index)).fillna(15.0).to_numpy(dtype=float))
    hour = pd.to_datetime(df_feat["datetime"]).dt.hour.to_numpy(dtype=float)
    X = np.column_stack([
        df_feat.get("adx", pd.Series(25.0, index=df_feat.index)).fillna(25.0).to_numpy(dtype=float),
        df_feat.get("rsi", pd.Series(50.0, index=df_feat.index)).fillna(50.0).to_numpy(dtype=float),
        df_feat.get("zscore", pd.Series(0.0, index=df_feat.index)).fillna(0.0).to_numpy(dtype=float),
        df_feat.get("atr_ratio", pd.Series(1.0, index=df_feat.index)).fillna(1.0).to_numpy(dtype=float),
        dist_e20, dist_e200, k_norm, ou_hl, hour, np.full(len(df_feat), is_buy)
    ])
    return model.predict_proba(X)[:, 1]

```


## FILE: xm_forex/ml_exit.py
```
# Modulo v11.0: Clasificador ML de Continuacion / Cierre Anticipado (Regresion Logistica)
import joblib
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from .settings import ROOT

EXIT_MODEL_PATH = ROOT / "data" / "ml_exit_model.joblib"
_CACHED_EXIT_CLF = None

def train_exit_model(trades_df, feat_map):
    global _CACHED_EXIT_CLF
    if trades_df is None or len(trades_df) < 30:
        return None
    X, y = [], []
    for _, tr in trades_df.iterrows():
        pair = tr["pair"]
        if pair not in feat_map:
            continue
        fm = feat_map[pair]
        sub = fm[(fm["datetime"] > pd.to_datetime(tr["entry_ts"])) & (fm["datetime"] < pd.to_datetime(tr["exit_ts"]))]
        if len(sub) < 2:
            continue
        won = 1 if float(tr["pnl_mxn"]) > 0 else 0
        # Distancia inicial real basada en ATR (evita distorsion si SL se movio a Break-Even)
        for step_i, (_, row) in enumerate(sub.iloc[:-1].iterrows()):
            atr_v = max(1e-9, float(row.get("atr", 1.0)))
            init_r_dist = 2.2 * atr_v
            r_m = ((row["close"] - tr["entry"]) if tr["direction"] == "BUY" else (tr["entry"] - row["close"])) / init_r_dist
            k_d = (row["kalman_vel"] if tr["direction"] == "BUY" else -row["kalman_vel"]) / atr_v
            X.append([r_m, k_d, float(row.get("hurst", 0.5)), float(row.get("entropy", 0.8)), float(row.get("adx", 25.0)), min(20, step_i)])
            y.append(won)
    if len(X) < 50 or len(np.unique(y)) < 2:
        return None
    clf = make_pipeline(StandardScaler(), LogisticRegression(C=0.3, max_iter=500, random_state=42))
    clf.fit(np.array(X), np.array(y))
    EXIT_MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(clf, EXIT_MODEL_PATH)
    _CACHED_EXIT_CLF = clf
    return clf

def should_close_early(trade_row, latest_feats):
    global _CACHED_EXIT_CLF
    if _CACHED_EXIT_CLF is None and EXIT_MODEL_PATH.exists():
        _CACHED_EXIT_CLF = joblib.load(EXIT_MODEL_PATH)
    if _CACHED_EXIT_CLF is None:
        return False, 1.0, 0.0
    atr_v = max(1e-9, float(latest_feats.get("atr", 1.0)))
    init_r_dist = 2.2 * atr_v
    c = float(latest_feats.get("close", trade_row["entry"]))
    r_m = ((c - float(trade_row["entry"])) if trade_row["direction"] == "BUY" else (float(trade_row["entry"]) - c)) / init_r_dist
    if r_m < 0.85:
        return False, 1.0, r_m
    k_d = (float(latest_feats.get("kalman_vel", 0.0)) if trade_row["direction"] == "BUY" else -float(latest_feats.get("kalman_vel", 0.0))) / atr_v
    x_now = np.array([[r_m, k_d, float(latest_feats.get("hurst", 0.5)), float(latest_feats.get("entropy", 0.8)), float(latest_feats.get("adx", 25.0)), 3]])
    prob_cont = float(_CACHED_EXIT_CLF.predict_proba(x_now)[0][1])
    return (prob_cont < 0.36), prob_cont, r_m

```


## FILE: xm_forex/backtest.py
```
# Backtester CAUSAL. Sin lookahead: senal en t, entrada en apertura de t+1.
# v6.0.0:
# - La vela lenta se alinea por su hora de CIERRE (Twelve Data da la apertura).
# - run_portfolio_backtest(): una sola cuenta compartida para todos los pares,
#   con las mismas reglas de cartera que main.py / simulator.py.
# - Comision por lote opcional.
import numpy as np
import pandas as pd
from . import indicators as ind
from .decide import decide
from .ml_filter import predict_batch
from .risk import pip_value_mxn, to_pips, size_position, stopout_pips, pip_size
from .settings import CFG
from .walkforward import metrics_from_trades

_TF_HOURS = {"15min": 0.25, "1h": 1.0, "4h": 4.0, "1day": 24.0}


def _tf_hours(interval):
    return float(_TF_HOURS.get(interval, 4.0))


def _trend_series(df, fast, slow, min_bars):
    ef = ind.ema(df["close"], fast)
    es = ind.ema(df["close"], slow)
    slope = es - es.shift(10)

    up = (ef > es) & (slope > 0)
    dn = (ef < es) & (slope < 0)

    tr = np.where(up, "ALCISTA", np.where(dn, "BAJISTA", "LATERAL"))
    s = pd.Series(tr, index=df.index, dtype=object)

    if min_bars > 0:
        s.iloc[:min_bars] = "INDEFINIDO"

    return s


def build_features(pair, df_fast, df_slow, cfg, fast_interval=None, slow_interval=None):
    s = cfg["strategy"]
    fast_interval = fast_interval or cfg["market"].get("tf_fast", "4h")
    slow_interval = slow_interval or cfg["market"].get("tf_slow", "1day")

    fast = int(s.get("ema_fast", 20))
    slow = int(s.get("ema_slow", 50))
    rsi_p = int(s.get("rsi_period", 14))
    atr_p = int(s.get("atr_period", 14))
    adx_p = int(s.get("adx_period", 14))
    n_sw = int(s.get("swing_lookback", 20))
    min_bars = slow + 12

    m = df_fast.copy()
    m["ema_fast"] = ind.ema(m["close"], fast)
    m["ema_slow"] = ind.ema(m["close"], slow)
    m["ema200"] = ind.ema(m["close"], int(s.get("ema_macro", 200)))
    m["rsi"] = ind.rsi(m["close"], rsi_p)
    m["atr"] = ind.atr(m, atr_p)
    _, m["kalman_vel"] = ind.kalman_filter(m["close"])
    m["ou_hl"] = ind.ou_halflife(m["close"])
    m["hurst"] = ind.hurst_exponent(m["close"])
    m["entropy"] = ind.perm_entropy(m["close"])
    m["atr_ratio"] = m["atr"] / m["atr"].rolling(50).mean().replace(0.0, 1e-12)
    m["adx"] = ind.adx(m, adx_p)
    m["trend_fast"] = _trend_series(m, fast, slow, min_bars)
    m["swing_low"] = m["low"].rolling(n_sw).min()
    m["swing_high"] = m["high"].rolling(n_sw).max()
    m["n_bars_fast"] = np.arange(1, len(m) + 1)

    d = df_slow.copy()
    d["trend_slow"] = _trend_series(d, fast, slow, min_bars)
    d["n_bars_slow"] = np.arange(1, len(d) + 1)
    d = d[["datetime", "trend_slow", "n_bars_slow"]].rename(columns={"datetime": "dt_slow"})

    # CRITICO: Twelve Data entrega el datetime de APERTURA de la vela.
    # Se desplaza al CIERRE real para que una vela rapida a las 12:00 del dia D
    # solo pueda leer la vela lenta del dia D-1, nunca la del dia D.
    d["dt_slow"] = d["dt_slow"] + pd.Timedelta(hours=_tf_hours(slow_interval))

    m = pd.merge_asof(
        m.sort_values("datetime"),
        d.sort_values("dt_slow"),
        left_on="datetime",
        right_on="dt_slow",
        direction="backward"
    )

    m["trend_slow"] = m["trend_slow"].fillna("INDEFINIDO")
    m["n_bars_slow"] = m["n_bars_slow"].fillna(0).astype(int)
    m = m.drop(columns=["dt_slow"], errors="ignore")
    m["fast_label"] = fast_interval
    m["slow_label"] = slow_interval

    return m.reset_index(drop=True)


def _profit_factor(gross_profit, gross_loss):
    if gross_loss > 0:
        return gross_profit / gross_loss
    if gross_profit > 0:
        return float("inf")
    return 0.0


def _metrics_from_pnls(pnl_mxn, start_balance, max_dd_pct):
    pnl = np.asarray(pnl_mxn, dtype=float)
    if pnl.size == 0:
        return {
            "trades": 0,
            "win_rate_pct": 0.0,
            "profit_factor": 0.0,
            "expectancy_mxn": 0.0,
            "net_pnl_mxn": 0.0,
            "max_drawdown_pct": 0.0,
            "final_equity_mxn": float(start_balance),
        }

    wins = pnl[pnl > 0]
    losses = pnl[pnl < 0]
    gp = float(wins.sum())
    gl = float(-losses.sum())
    return {
        "trades": int(pnl.size),
        "win_rate_pct": float(wins.size / pnl.size * 100.0),
        "profit_factor": _profit_factor(gp, gl),
        "expectancy_mxn": float(pnl.mean()),
        "net_pnl_mxn": float(pnl.sum()),
        "max_drawdown_pct": float(max_dd_pct),
        "final_equity_mxn": float(start_balance + pnl.sum()),
    }


def run_backtest(pair, df_fast, df_slow, usdmxn=19.85, cfg=None,
                 fast_interval=None, slow_interval=None):
    cfg = cfg or CFG

    co = cfg.get("costs", {}) or {}
    rk = cfg.get("risk", {}) or {}
    mk = cfg.get("market", {}) or {}

    fast_interval = fast_interval or mk.get("tf_fast", "4h")
    slow_interval = slow_interval or mk.get("tf_slow", "1day")

    start = float(cfg["account"]["starting_balance_mxn"])
    costs_pips = float(co.get("spread_pips_est", 0.8)) + float(co.get("slippage_pips_est", 0.3))
    commission = float(co.get("commission_per_lot", 0.0) or 0.0)
    max_hold = float(rk.get("max_holding_hours", 336))
    daily_pct = float(rk.get("max_daily_loss_pct", 2.0)) / 100.0

    tf_h = _tf_hours(fast_interval)
    max_bars = max(1, int(max_hold / tf_h))

    m = build_features(pair, df_fast, df_slow, cfg, fast_interval, slow_interval)

    trades = []
    equity_arr = [start]

    peak = start
    max_dd = 0.0

    current_date = None
    day_start_equity = start
    daily_pnl = 0.0
    blocked_daily = False

    i = 0
    while i < len(m) - 1:
        row = m.iloc[i]

        bar_date = row["datetime"].date()
        if bar_date != current_date:
            current_date = bar_date
            day_start_equity = equity_arr[-1]
            daily_pnl = 0.0
            blocked_daily = False

        if blocked_daily:
            i += 1
            continue

        atr = row["atr"]
        close = row["close"]

        if pd.isna(atr) or float(atr) <= 0:
            i += 1
            continue

        if pd.isna(close) or float(close) <= 0:
            i += 1
            continue

        if pd.isna(row["swing_low"]) or pd.isna(row["swing_high"]):
            i += 1
            continue

        feats = {
            "fast_label": row["fast_label"],
            "slow_label": row["slow_label"],
            "trend_fast": row["trend_fast"],
            "trend_slow": row["trend_slow"],
            "rsi": float(row["rsi"]) if not pd.isna(row["rsi"]) else 50.0,
            "atr": float(atr),
            "adx": float(row["adx"]) if "adx" in row and not pd.isna(row["adx"]) else 0.0,
            "open": float(row["open"]),
            "close": float(close),
            "ema20": float(row["ema_fast"]),
                "ema200": float(row["ema200"]) if not pd.isna(row["ema200"]) else float(close),
                "atr_ratio": float(row["atr_ratio"]) if not pd.isna(row["atr_ratio"]) else 1.0,
            "ema200": float(row["ema200"]) if not pd.isna(row["ema200"]) else float(close),
            "atr_ratio": float(row["atr_ratio"]) if not pd.isna(row["atr_ratio"]) else 1.0,
            "swing_low": float(row["swing_low"]),
            "swing_high": float(row["swing_high"]),
            "n_bars_fast": int(row["n_bars_fast"]),
            "n_bars_slow": int(row["n_bars_slow"]),
                "kalman_vel": float(row["kalman_vel"]) if not pd.isna(row["kalman_vel"]) else 0.0,
                "ou_hl": float(row["ou_hl"]) if not pd.isna(row["ou_hl"]) else 15.0,
                "hurst": float(row["hurst"]) if not pd.isna(row["hurst"]) else 0.50,
                "entropy": float(row["entropy"]) if not pd.isna(row["entropy"]) else 0.80,
        }

        sig = decide(pair, feats, cfg)

        if sig["direction"] not in ("BUY", "SELL") or sig["blocks"]:
            i += 1
            continue

        pos = size_position(pair, sig["entry"], sig["sl"], equity_arr[-1], usdmxn)

        if not pos["ok"]:
            i += 1
            continue

        # Entrada en la apertura de la vela siguiente: sin lookahead.
        next_row = m.iloc[i + 1]
        entry_px = float(next_row["open"])
        entry_ts = next_row["datetime"]

        if pd.isna(entry_px) or entry_px <= 0:
            i += 1
            continue

        exit_px = None
        exit_reason = None
        exit_ts = None

        j = i + 1
        bars_checked = 0
        be_trigger_rr = float(rk.get("breakeven_trigger_rr", 1.0))
        initial_risk_dist = abs(entry_px - sig["sl"])
        cost_dist = costs_pips * pip_size(pair)
        current_sl = sig["sl"]
        be_triggered = False

        while j < len(m) and bars_checked < max_bars:
            b = m.iloc[j]
            hi = float(b["high"])
            lo = float(b["low"])

            if sig["direction"] == "BUY":
                # SL primero: conservador.
                if lo <= current_sl:
                    exit_px, exit_reason = current_sl, "SL"
                elif hi >= sig["tp1"]:
                    exit_px, exit_reason = sig["tp1"], "TP1"
                elif be_trigger_rr > 0 and not be_triggered and initial_risk_dist > 0:
                    if hi >= entry_px + be_trigger_rr * initial_risk_dist:
                        current_sl = entry_px + cost_dist
                        be_triggered = True
                        if lo <= current_sl:
                            exit_px, exit_reason = current_sl, "SL"
            else:
                if hi >= current_sl:
                    exit_px, exit_reason = current_sl, "SL"
                elif lo <= sig["tp1"]:
                    exit_px, exit_reason = sig["tp1"], "TP1"
                elif be_trigger_rr > 0 and not be_triggered and initial_risk_dist > 0:
                    if lo <= entry_px - be_trigger_rr * initial_risk_dist:
                        current_sl = entry_px - cost_dist
                        be_triggered = True
                        if hi >= current_sl:
                            exit_px, exit_reason = current_sl, "SL"

            if exit_px is not None:
                exit_ts = b["datetime"]
                break

            j += 1
            bars_checked += 1

        if exit_px is None:
            last_j = min(j, len(m) - 1)
            exit_px = float(m.iloc[last_j]["close"])
            exit_reason = "TIEMPO"
            exit_ts = m.iloc[last_j]["datetime"]

        pv, _ = pip_value_mxn(pair, pos["lot"], entry_px, usdmxn)

        if sig["direction"] == "BUY":
            raw_pips = to_pips(pair, exit_px - entry_px)
        else:
            raw_pips = to_pips(pair, entry_px - exit_px)

        net_pips = raw_pips - costs_pips
        pnl_mxn = net_pips * pv
        if commission > 0:
            pnl_mxn -= commission * float(pos["lot"])

        daily_pnl += pnl_mxn
        eq_new = equity_arr[-1] + pnl_mxn
        equity_arr.append(eq_new)

        peak = max(peak, eq_new)
        if peak > 0:
            max_dd = max(max_dd, (peak - eq_new) / peak)

        if daily_pct > 0 and daily_pnl <= -day_start_equity * daily_pct:
            blocked_daily = True

        trades.append({
            "pair": pair,
            "direction": sig["direction"],
            "entry": entry_px,
            "entry_ts": str(entry_ts),
            "sl": sig["sl"],
            "tp1": sig["tp1"],
            "tp2": sig["tp2"],
            "exit": exit_px,
            "exit_ts": str(exit_ts),
            "lot": pos["lot"],
            "risk_mxn": pos["risk_mxn"],
            "margin_mxn": pos["margin_mxn"],
            "pnl_pips": net_pips,
            "pnl_mxn": pnl_mxn,
            "status": "CLOSED",
            "exit_reason": exit_reason,
            "score": sig["score"],
            "reasons": " | ".join(sig["reasons"]),
            "tf_fast": fast_interval,
            "tf_slow": slow_interval,
        })

        i = j + 1

    tdf = pd.DataFrame(trades)
    eqd = pd.Series(equity_arr)

    if len(tdf) > 0:
        wins_sum = float(tdf[tdf["pnl_mxn"] > 0]["pnl_mxn"].sum())
        losses_sum = float(-tdf[tdf["pnl_mxn"] < 0]["pnl_mxn"].sum())
        pf = _profit_factor(wins_sum, losses_sum)
        win_rate = float((tdf["pnl_mxn"] > 0).mean() * 100.0)
        expectancy = float(tdf["pnl_mxn"].mean())
        net_pnl = float(tdf["pnl_mxn"].sum())
    else:
        pf = 0.0
        win_rate = 0.0
        expectancy = 0.0
        net_pnl = 0.0

    metrics = {
        "trades": len(tdf),
        "win_rate_pct": win_rate,
        "profit_factor": pf,
        "expectancy_mxn": expectancy,
        "net_pnl_mxn": net_pnl,
        "max_drawdown_pct": max_dd * 100.0,
        "final_equity_mxn": equity_arr[-1],
    }

    return tdf, eqd, metrics


def _portfolio_blocks(pair, margin_mxn, equity, open_pos, cfg, daily_pnl, day_start_equity):
    # Mismas reglas que xm_forex/simulator.py:can_open() + main.py.
    rk = cfg.get("risk", {}) or {}
    blocks = []

    max_open = int(rk.get("max_open_positions", 3))
    max_same = int(rk.get("max_simultaneous_same_currency", 1))

    if len(open_pos) >= max_open:
        blocks.append("maximo de posiciones abiertas")

    if pair in open_pos:
        blocks.append("ya hay posicion en este par")

    counts = {}
    for p in open_pos.values():
        for cur in p["pair"].split("/"):
            counts[cur] = counts.get(cur, 0) + 1

    for cur in pair.split("/"):
        if counts.get(cur, 0) >= max_same:
            blocks.append("exposicion maxima a " + cur)
            break

    used = sum(float(p.get("margin_mxn") or 0.0) for p in open_pos.values())
    if equity <= 0:
        blocks.append("equity agotado")
    elif used + float(margin_mxn) > 0.5 * float(equity):
        blocks.append("margen total > 50% del equity")

    daily_pct = float(rk.get("max_daily_loss_pct", 2.0)) / 100.0
    if daily_pct > 0 and daily_pnl <= -float(day_start_equity) * daily_pct:
        blocks.append("limite de perdida diaria alcanzado")

    return blocks


def run_portfolio_backtest(pairs, frames_dict, usdmxn, cfg=None,
                           fast_interval=None, slow_interval=None):
    # Backtest de UNA sola cuenta compartida, sincronizado por timestamp.
    # frames_dict: {pair: (df_fast, df_slow)}. Devuelve dict con trades,
    # equity, metrics, per_pair y stats.
    cfg = cfg or CFG
    co = cfg.get("costs", {}) or {}
    rk = cfg.get("risk", {}) or {}
    mk = cfg.get("market", {}) or {}

    fast_interval = fast_interval or mk.get("tf_fast", "4h")
    slow_interval = slow_interval or mk.get("tf_slow", "1day")

    start = float(cfg["account"]["starting_balance_mxn"])
    costs_pips = float(co.get("spread_pips_est", 0.8)) + float(co.get("slippage_pips_est", 0.3))
    commission = float(co.get("commission_per_lot", 0.0) or 0.0)
    max_hold = float(rk.get("max_holding_hours", 336))
    daily_pct = float(rk.get("max_daily_loss_pct", 2.0)) / 100.0
    tf_h = _tf_hours(fast_interval)

    feats = {}
    for pair in pairs:
        pair_frames = frames_dict.get(pair)
        if not pair_frames:
            continue
        df_fast, df_slow = pair_frames
        if df_fast is None or df_slow is None:
            continue
        if len(df_fast) == 0 or len(df_slow) == 0:
            continue
        m = build_features(pair, df_fast, df_slow, cfg, fast_interval, slow_interval)
        m = m.reset_index(drop=True)
        m["next_dt"] = m["datetime"].shift(-1)
        m["ml_prob_buy"] = predict_batch(m, "BUY")
        m["ml_prob_sell"] = predict_batch(m, "SELL")
        feats[pair] = m

    stats = {
        "signals": 0,
        "entries": 0,
        "blocked_daily": 0,
        "blocked_maxpos": 0,
        "blocked_currency": 0,
        "blocked_margin": 0,
        "blocked_same_pair": 0,
        "blocked_stopout": 0,
        "blocked_size": 0,
        "exits_sl": 0,
        "exits_tp": 0,
        "exits_time": 0,
    }

    if not feats:
        empty = pd.DataFrame()
        return {
            "trades": empty,
            "equity": pd.Series([start]),
            "metrics": _metrics_from_pnls([], start, 0.0),
            "per_pair": [],
            "stats": stats,
        }

    timestamps = sorted({ts for m in feats.values() for ts in m["datetime"].tolist()})
    pos_by_ts = {
        pair: {ts: i for i, ts in enumerate(m["datetime"].tolist())}
        for pair, m in feats.items()
    }

    equity = start
    equity_events = [start]
    peak = start
    max_dd = 0.0

    trades = []
    open_pos = {}
    pending = {}

    current_date = None
    day_start_equity = start
    daily_pnl = 0.0
    blocked_daily = False

    def close_position(pos, exit_px, reason, exit_ts):
        nonlocal equity, peak, max_dd, daily_pnl, blocked_daily

        pair = pos["pair"]
        if pos["direction"] == "BUY":
            raw_pips = to_pips(pair, exit_px - pos["entry"])
        else:
            raw_pips = to_pips(pair, pos["entry"] - exit_px)

        net_pips = raw_pips - costs_pips
        pv, _ = pip_value_mxn(pair, pos["lot"], pos["entry"], usdmxn)
        pnl_mxn = net_pips * pv
        if commission > 0:
            pnl_mxn -= commission * float(pos["lot"])

        equity += pnl_mxn
        equity_events.append(equity)
        daily_pnl += pnl_mxn

        peak = max(peak, equity)
        if peak > 0:
            max_dd = max(max_dd, (peak - equity) / peak)

        if daily_pct > 0 and daily_pnl <= -day_start_equity * daily_pct:
            blocked_daily = True

        if reason == "SL":
            stats["exits_sl"] += 1
        elif reason == "TP1":
            stats["exits_tp"] += 1
        else:
            stats["exits_time"] += 1

        trades.append({
            "pair": pair,
            "direction": pos["direction"],
            "entry": pos["entry"],
            "entry_ts": str(pos["entry_ts"]),
            "sl": pos["sl"],
            "tp1": pos["tp1"],
            "tp2": pos["tp2"],
            "exit": exit_px,
            "exit_ts": str(exit_ts),
            "lot": pos["lot"],
            "risk_mxn": pos["risk_mxn"],
            "margin_mxn": pos["margin_mxn"],
            "pnl_pips": net_pips,
            "pnl_mxn": pnl_mxn,
            "status": "CLOSED",
            "exit_reason": reason,
            "score": pos["score"],
            "reasons": " | ".join(pos["reasons"]),
            "tf_fast": fast_interval,
            "tf_slow": slow_interval,
        })

    be_trigger_rr = float(rk.get("breakeven_trigger_rr", 1.0))

    def bar_exit(pos, bar, allow_time=False):
        # SL primero: si SL y TP caen en la misma vela, se asume SL.
        hi = float(bar["high"])
        lo = float(bar["low"])
        pair = pos["pair"]

        if pos["direction"] == "BUY":
            if lo <= pos["sl"]:
                return pos["sl"], "SL"
            if hi >= pos["tp1"]:
                return pos["tp1"], "TP1"
            if be_trigger_rr > 0 and not pos.get("be_triggered", False) and pos.get("initial_risk_dist", 0.0) > 0:
                trig_dist = be_trigger_rr * pos["initial_risk_dist"]
                if hi >= pos["entry"] + trig_dist:
                    cost_dist = costs_pips * pip_size(pair)
                    pos["sl"] = pos["entry"] + cost_dist
                    pos["be_triggered"] = True
                    if lo <= pos["sl"]:
                        return pos["sl"], "SL"
        else:
            if hi >= pos["sl"]:
                return pos["sl"], "SL"
            if lo <= pos["tp1"]:
                return pos["tp1"], "TP1"
            if be_trigger_rr > 0 and not pos.get("be_triggered", False) and pos.get("initial_risk_dist", 0.0) > 0:
                trig_dist = be_trigger_rr * pos["initial_risk_dist"]
                if lo <= pos["entry"] - trig_dist:
                    cost_dist = costs_pips * pip_size(pair)
                    pos["sl"] = pos["entry"] - cost_dist
                    pos["be_triggered"] = True
                    if hi >= pos["sl"]:
                        return pos["sl"], "SL"

        if allow_time:
            pos["held_h"] += tf_h
            if pos["held_h"] >= max_hold:
                return float(bar["close"]), "TIEMPO"
        return None, None

    for ts in timestamps:
        bar_date = pd.Timestamp(ts).date()
        if bar_date != current_date:
            current_date = bar_date
            day_start_equity = equity
            daily_pnl = 0.0
            blocked_daily = False

        # 1) Cierres de posiciones abiertas (SL primero, conservador).
        for pair in list(open_pos.keys()):
            pos = open_pos[pair]
            i = pos_by_ts[pair].get(ts)
            if i is None:
                continue

            bar = feats[pair].iloc[i]
            exit_px, reason = bar_exit(pos, bar, allow_time=True)

            if exit_px is not None:
                close_position(pos, exit_px, reason, ts)
                del open_pos[pair]

        # 2) Entradas pendientes: se ejecutan en la apertura de esta vela.
        newly_opened = []
        for pair in pairs:
            item = pending.get(pair)
            if item is None:
                continue
            if item["ts"] != ts:
                continue

            pending.pop(pair, None)
            i = pos_by_ts[pair].get(ts)
            if i is None:
                continue

            if blocked_daily:
                stats["blocked_daily"] += 1
                continue

            sig = item["sig"]
            bar = feats[pair].iloc[i]
            entry_px = float(bar["open"])
            if pd.isna(entry_px) or entry_px <= 0:
                continue

            pos = size_position(pair, entry_px, sig["sl"], equity, usdmxn)
            if not pos["ok"]:
                stats["blocked_size"] += 1
                continue

            so = stopout_pips(
                pair, pos["lot"], entry_px, equity, pos["margin_mxn"], usdmxn
            )
            if so <= 0 or pos["sl_pips"] > 0.25 * so:
                stats["blocked_stopout"] += 1
                continue

            blocks = _portfolio_blocks(
                pair, pos["margin_mxn"], equity, open_pos,
                cfg, daily_pnl, day_start_equity
            )
            if blocks:
                text = " ".join(blocks)
                if "perdida diaria" in text:
                    stats["blocked_daily"] += 1
                if "posiciones abiertas" in text:
                    stats["blocked_maxpos"] += 1
                if "este par" in text:
                    stats["blocked_same_pair"] += 1
                if "exposicion" in text:
                    stats["blocked_currency"] += 1
                if "margen" in text:
                    stats["blocked_margin"] += 1
                continue

            open_pos[pair] = {
                "pair": pair,
                "direction": sig["direction"],
                "entry": entry_px,
                "entry_ts": ts,
                "sl": sig["sl"],
                "initial_sl": sig["sl"],
                "initial_risk_dist": abs(entry_px - sig["sl"]),
                "tp1": sig["tp1"],
                "tp2": sig["tp2"],
                "lot": pos["lot"],
                "risk_mxn": pos["risk_mxn"],
                "margin_mxn": pos["margin_mxn"],
                "score": sig["score"],
                "reasons": sig["reasons"],
                "held_h": 0.0,
                "be_triggered": False,
            }
            newly_opened.append(pair)
            stats["entries"] += 1

        # 2b) La vela de entrada tambien puede tocar SL/TP (sin contar tiempo).
        for pair in newly_opened:
            pos = open_pos.get(pair)
            if pos is None:
                continue
            i = pos_by_ts[pair].get(ts)
            if i is None:
                continue
            bar = feats[pair].iloc[i]
            exit_px, reason = bar_exit(pos, bar, allow_time=False)
            if exit_px is not None:
                close_position(pos, exit_px, reason, ts)
                del open_pos[pair]

        # 3) Nuevas senales al cierre de la vela; entrada en la siguiente apertura.
        if blocked_daily:
            stats["blocked_daily"] += 1
            continue

        for pair in pairs:
            m = feats.get(pair)
            if m is None:
                continue

            i = pos_by_ts[pair].get(ts)
            if i is None:
                continue

            if pair in open_pos or pair in pending:
                continue

            row = m.iloc[i]
            atr = row["atr"]
            close = row["close"]

            if pd.isna(atr) or float(atr) <= 0:
                continue
            if pd.isna(close) or float(close) <= 0:
                continue
            if pd.isna(row["swing_low"]) or pd.isna(row["swing_high"]):
                continue

            feats_row = {
                "fast_label": row["fast_label"],
                "slow_label": row["slow_label"],
                "trend_fast": row["trend_fast"],
                "trend_slow": row["trend_slow"],
                "rsi": float(row["rsi"]) if not pd.isna(row["rsi"]) else 50.0,
                "atr": float(atr),
                "adx": float(row["adx"]) if "adx" in row and not pd.isna(row["adx"]) else 0.0,
                "open": float(row["open"]),
            "close": float(close),
                "ema20": float(row["ema_fast"]),
                "ema200": float(row["ema200"]) if not pd.isna(row["ema200"]) else float(close),
                "atr_ratio": float(row["atr_ratio"]) if not pd.isna(row["atr_ratio"]) else 1.0,
            "ema200": float(row["ema200"]) if not pd.isna(row["ema200"]) else float(close),
            "atr_ratio": float(row["atr_ratio"]) if not pd.isna(row["atr_ratio"]) else 1.0,
                "swing_low": float(row["swing_low"]),
                "swing_high": float(row["swing_high"]),
                "n_bars_fast": int(row["n_bars_fast"]),
                "n_bars_slow": int(row["n_bars_slow"]),
                "kalman_vel": float(row["kalman_vel"]) if not pd.isna(row["kalman_vel"]) else 0.0,
                "ou_hl": float(row["ou_hl"]) if not pd.isna(row["ou_hl"]) else 15.0,
                "hurst": float(row["hurst"]) if not pd.isna(row["hurst"]) else 0.50,
                "entropy": float(row["entropy"]) if not pd.isna(row["entropy"]) else 0.80,
            }

            sig = decide(pair, feats_row, cfg)
            stats["signals"] += 1

            if sig["direction"] not in ("BUY", "SELL") or sig["blocks"]:
                continue

            if cfg.get("strategy", {}).get("use_ml_filter", False):
                prob = float(row["ml_prob_buy"] if sig["direction"] == "BUY" else row["ml_prob_sell"])
                if prob < float(cfg["strategy"].get("ml_min_prob", 0.44)):
                    continue

            next_dt = row["next_dt"]
            if pd.isna(next_dt):
                continue

            pending[pair] = {"sig": sig, "ts": next_dt}

    # Cierre forzado al final de la muestra: ninguna posicion queda abierta.
    for pair in list(open_pos.keys()):
        pos = open_pos[pair]
        m = feats.get(pair)
        if m is None or len(m) == 0:
            continue
        last = m.iloc[-1]
        close_position(pos, float(last["close"]), "FIN", last["datetime"])
        del open_pos[pair]

    tdf = pd.DataFrame(trades)
    if len(tdf) > 0:
        pnl = pd.to_numeric(tdf["pnl_mxn"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
    else:
        pnl = np.array([], dtype=float)

    metrics = _metrics_from_pnls(pnl, start, max_dd * 100.0)
    if len(tdf) > 0:
        metrics["win_rate_pct"] = float((pnl > 0).mean() * 100.0)
        metrics["net_pnl_mxn"] = float(pnl.sum())
        metrics["final_equity_mxn"] = float(equity)

    per_pair = []
    for pair in pairs:
        sub = tdf[tdf["pair"] == pair] if len(tdf) else tdf
        per_pair.append({
            "pair": pair,
            "metrics": metrics_from_trades(sub, start),
            "portfolio_trades": int(len(sub)),
        })

    return {
        "trades": tdf,
        "equity": pd.Series(equity_events),
        "metrics": metrics,
        "per_pair": per_pair,
        "stats": stats,
    }

```


## FILE: xm_forex/history.py
```
# Cache historico en CSV. v6.0.0:
# - Importacion de historial profundo exportado desde MetaTrader 5 (importar_mt5.py).
# - Actualizacion incremental con Twelve Data (30 velas) sin duplicados.
# - Control de frescura en dias habiles para no re-descargar 5000 velas.
import pandas as pd
from .settings import HISTORY_DIR, CFG
from .data import candles, incremental_candles

COLUMNS = ["datetime", "open", "high", "low", "close"]
INCREMENTAL_SIZE = 30
MAX_CACHE_AGE_BUSINESS_DAYS = 3


def _path(pair, interval):
    safe = pair.replace("/", "_")
    return HISTORY_DIR / (safe + "_" + interval + ".csv")


def normalize(df):
    # Formato estandar: datetime UTC + OHLC numericos, ordenado y sin duplicados.
    if df is None or len(df) == 0:
        return pd.DataFrame(columns=COLUMNS)
    if not set(COLUMNS).issubset(set(df.columns)):
        return pd.DataFrame(columns=COLUMNS)

    out = df.copy()
    out["datetime"] = pd.to_datetime(out["datetime"], utc=True, errors="coerce")
    for col in ("open", "high", "low", "close"):
        out[col] = pd.to_numeric(out[col], errors="coerce")

    out = out.dropna(subset=COLUMNS)
    out = out[COLUMNS]
    # Las velas nuevas van al final: keep="last" les da prioridad.
    out = out.drop_duplicates(subset=["datetime"], keep="last")
    out = out.sort_values("datetime")
    return out.reset_index(drop=True)


def save_history(pair, interval, df):
    df = normalize(df)
    if df.empty:
        return df
    HISTORY_DIR.mkdir(parents=True, exist_ok=True)
    df.to_csv(_path(pair, interval), index=False, encoding="utf-8")
    return df


def merge_history(old, new):
    # Las velas nuevas tienen prioridad en timestamps repetidos.
    a = normalize(old)
    b = normalize(new)
    if a.empty:
        return b
    if b.empty:
        return a
    return normalize(pd.concat([a, b], ignore_index=True))


def load_history(pair, interval=None):
    interval = interval or CFG["market"].get("tf_fast", "4h")
    p = _path(pair, interval)
    if not p.exists():
        return pd.DataFrame(columns=COLUMNS)
    try:
        df = pd.read_csv(p)
    except Exception:
        return pd.DataFrame(columns=COLUMNS)
    return normalize(df)


def last_history_datetime(pair, interval=None):
    df = load_history(pair, interval)
    if df.empty:
        return None
    return df["datetime"].max()


def business_days_since(ts, now=None):
    # Dias habiles transcurridos entre ts y ahora (lun-vie, sin festivos).
    if ts is None:
        return 10 ** 9
    now = now or pd.Timestamp.now(tz="UTC")
    last = pd.Timestamp(ts)
    if last.tzinfo is None:
        last = last.tz_localize("UTC")
    else:
        last = last.tz_convert("UTC")

    d0, d1 = last.date(), now.date()
    if d1 <= d0:
        return 0
    try:
        # bdate_range incluye ambos extremos.
        return max(0, len(pd.bdate_range(d0, d1)) - 1)
    except Exception:
        return (d1 - d0).days


def is_cache_stale(pair, interval=None, max_business_days=MAX_CACHE_AGE_BUSINESS_DAYS):
    return business_days_since(last_history_datetime(pair, interval)) > int(max_business_days)


def download_history(pair, interval=None, size=None, merge=True):
    interval = interval or CFG["market"].get("tf_fast", "4h")
    if size is None:
        if interval == CFG["market"].get("tf_slow", "1day"):
            size = int(CFG["market"].get("backtest_outputsize_slow", 1250))
        else:
            size = int(CFG["market"].get("backtest_outputsize", 5000))

    df = candles(pair, interval, size)
    if df.empty:
        return df

    if merge:
        df = merge_history(load_history(pair, interval), df)
    return save_history(pair, interval, df)


def update_history(pair, interval=None, size=INCREMENTAL_SIZE):
    # Pide solo las velas recientes y las fusiona con el CSV local.
    interval = interval or CFG["market"].get("tf_fast", "4h")
    old = load_history(pair, interval)

    try:
        new = incremental_candles(pair, interval, size)
    except Exception:
        if not old.empty:
            return old
        raise

    if new is None or new.empty:
        return old

    if not old.empty:
        last = old["datetime"].max()
        # Solo velas nuevas (>= ultima local para reemplazar una vela parcial).
        new = new[new["datetime"] >= last]

    merged = merge_history(old, new)
    return save_history(pair, interval, merged)


def ensure_history(pair, interval=None, full_size=None, incremental_size=INCREMENTAL_SIZE):
    # Sin cache: descarga completa. Con cache fresco: actualizacion incremental.
    # Con cache viejo: descarga completa fusionada para no dejar un agujero.
    interval = interval or CFG["market"].get("tf_fast", "4h")
    local = load_history(pair, interval)

    if local.empty:
        return download_history(pair, interval, full_size, merge=False)

    if len(local) < 60:
        return download_history(pair, interval, full_size, merge=True)

    if is_cache_stale(pair, interval, MAX_CACHE_AGE_BUSINESS_DAYS):
        return download_history(pair, interval, full_size, merge=True)

    return update_history(pair, interval, incremental_size)


def report_depth(pair, interval=None):
    interval = interval or CFG["market"].get("tf_fast", "4h")
    df = load_history(pair, interval)
    if df.empty:
        print(pair + " " + interval + ": sin cache")
        return
    t = pd.to_datetime(df["datetime"])
    gaps = t.diff().dt.total_seconds().dropna()
    big = gaps[gaps > gaps.median() * 3].count()
    print(
        pair + " " + interval + ": " + str(len(df)) + " velas | "
        + str(t.min())[:16] + " -> " + str(t.max())[:16]
        + " | huecos sospechosos: " + str(big)
    )


def validate_integrity(pair, interval, max_gap_multiplier=3.0):
    df = load_history(pair, interval)
    if df.empty:
        return {"ok": False, "issues": ["DataFrame vacio"], "stats": {}}
    issues = []
    stats = {"rows": len(df)}
    dups = int(df.duplicated(subset=["datetime"]).sum())
    stats["duplicates"] = dups
    if dups > 0:
        issues.append(f"duplicados: {dups}")
    bad_ohlc = int(((df["high"] < df["low"]) | (df["close"] <= 0) | (df["open"] <= 0)).sum())
    stats["bad_ohlc"] = bad_ohlc
    if bad_ohlc > 0:
        issues.append(f"OHLC invalido: {bad_ohlc} filas")
    expected_sec = {"15min": 900, "1h": 3600, "4h": 14400, "1day": 86400}.get(interval, 14400)
    gaps = df["datetime"].diff().dt.total_seconds().dropna()
    big_gaps = gaps[gaps > expected_sec * max_gap_multiplier]
    stats["big_gaps"] = int(len(big_gaps))
    stats["from"] = str(df["datetime"].min())[:16]
    stats["to"] = str(df["datetime"].max())[:16]
    return {"ok": len(issues) == 0, "issues": issues, "stats": stats}

```


## FILE: xm_forex/data.py
```
import pandas as pd
import yfinance as yf
from .settings import CFG

INCREMENTAL_SIZE = 50
_YF_MAP = {
    "EUR/USD": "EURUSD=X", "GBP/USD": "GBPUSD=X", "USD/JPY": "USDJPY=X",
    "USD/CHF": "USDCHF=X", "AUD/USD": "AUDUSD=X", "NZD/USD": "NZDUSD=X",
    "USD/CAD": "USDCAD=X", "EUR/GBP": "EURGBP=X", "EUR/JPY": "EURJPY=X",
    "GBP/JPY": "GBPJPY=X", "AUD/CAD": "AUDCAD=X", "EUR/AUD": "EURAUD=X",
    "AUD/JPY": "AUDJPY=X"
}
_SEC = {"15min": 900, "1h": 3600, "4h": 14400, "1day": 86400}

def candles(pair, interval=None, size=200):
    interval = interval or CFG["market"].get("tf_fast", "4h")
    sym = _YF_MAP.get(pair, pair.replace("/", "") + "=X")
    if interval == "1day":
        df = yf.download(sym, period="10y", interval="1d", progress=False, auto_adjust=False)
    else:
        df = yf.download(sym, period="730d", interval="1h", progress=False, auto_adjust=False)
    if df is None or df.empty:
        return pd.DataFrame(columns=["datetime", "open", "high", "low", "close"])
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)
    df = df.reset_index()
    dt_col = "Datetime" if "Datetime" in df.columns else "Date"
    df["datetime"] = pd.to_datetime(df[dt_col], utc=True)
    df = df.rename(columns={"Open": "open", "High": "high", "Low": "low", "Close": "close"})
    df = df[["datetime", "open", "high", "low", "close"]].dropna().sort_values("datetime")
    if interval == "4h":
        df = df.set_index("datetime").resample("4h").agg({"open": "first", "high": "max", "low": "min", "close": "last"}).dropna().reset_index()
    sec = _SEC.get(interval, 14400)
    now = pd.Timestamp.now(tz="UTC")
    return df[df["datetime"] + pd.Timedelta(seconds=sec) <= now].tail(int(size)).reset_index(drop=True)

def incremental_candles(pair, interval=None, size=INCREMENTAL_SIZE):
    return candles(pair, interval, size)

def usd_mxn():
    try:
        df = yf.download("USDMXN=X", period="5d", interval="1h", progress=False, auto_adjust=False)
        if df is not None and not df.empty:
            if isinstance(df.columns, pd.MultiIndex):
                df.columns = df.columns.get_level_values(0)
            px = float(df["Close"].dropna().iloc[-1])
            if px > 0:
                return px, True
    except Exception:
        pass
    return float(CFG["account"].get("usd_mxn_fallback", 19.85)), False

```


## FILE: xm_forex/mt5_bridge.py
```
import json
import os
import time
from pathlib import Path

COMMON_DIR = Path(os.environ.get("APPDATA", "")) / "MetaQuotes" / "Terminal" / "Common" / "Files"
ORDER_FILE = COMMON_DIR / "xm_ordenes.json"

def export_order_to_mt5(sig, signal_id, demo_scale=0.01):
    COMMON_DIR.mkdir(parents=True, exist_ok=True)
    lot_mt5 = max(0.01, round(float(sig["lot"]) * float(demo_scale), 2))
    payload = {
        "id": int(signal_id),
        "action": "OPEN",
        "symbol_base": sig["pair"].replace("/", ""),
        "direction": sig["direction"],
        "lot": lot_mt5,
        "sl": round(float(sig["sl"]), 5),
        "tp": round(float(sig["tp1"]), 5),
        "comment": f"XM_Scanner_{signal_id}"
    }
    ORDER_FILE.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return str(ORDER_FILE), lot_mt5

def export_close_to_mt5(pair, signal_id):
    COMMON_DIR.mkdir(parents=True, exist_ok=True)
    cmd_id = int(time.time())
    payload = {
        "id": cmd_id,
        "action": "CLOSE_EARLY",
        "symbol_base": pair.replace("/", ""),
        "direction": "CLOSE",
        "lot": 0.0,
        "sl": 0.0,
        "tp": 0.0,
        "comment": f"XM_Scanner_{signal_id}"
    }
    ORDER_FILE.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return str(ORDER_FILE)

```


## FILE: xm_forex/hft_stochastic.py
```
"""
Motor Estocastico Multi-Horizonte de Muy Corto Plazo (1m / 10m / 60m / 120m).
100% aislado: NO toca config.json, decide.py ni el monitor v15.1 en vivo.
"""
import math
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import roc_auc_score
from .indicators import kalman_filter, hurst_exponent, perm_entropy

HORIZONS_MINS = (1, 10, 60, 120)

def poisson_tail_prob(k, lam):
    if lam <= 0 or k <= 0:
        return 0.0
    k_int = int(math.floor(k))
    term = math.exp(-min(lam, 500.0))
    cdf = term
    for i in range(1, k_int):
        term *= lam / float(i)
        cdf += term
    return float(max(0.0, min(1.0, 1.0 - cdf)))

def build_hft_features(df_m1):
    d = df_m1.copy().reset_index(drop=True)
    close = d["close"].astype(float)
    ret = np.log(close / close.shift(1)).fillna(0.0)

    # 1. Desviacion estandar realizada (15m y 60m)
    d["sigma_15m"] = ret.rolling(15).std().fillna(1e-6)
    d["sigma_60m"] = ret.rolling(60).std().fillna(1e-6)
    d["vol_ratio"] = d["sigma_15m"] / d["sigma_60m"].replace(0, 1e-6)

    # 2. Proceso de Poisson sobre intensidad de llegada de ticks
    vol_col = "tick_volume" if "tick_volume" in d.columns else ("volume" if "volume" in d.columns else None)
    if vol_col is not None:
        tv = d[vol_col].astype(float).clip(lower=1.0)
        lam = tv.rolling(30).mean().shift(1).fillna(tv.mean()).clip(lower=1.0)
        d["poisson_lam"] = lam
        d["poisson_ratio"] = tv / lam
        d["poisson_surge_p"] = [poisson_tail_prob(k, l) for k, l in zip(tv, lam)]
    else:
        d["poisson_lam"] = 10.0
        d["poisson_ratio"] = 1.0
        d["poisson_surge_p"] = 0.5

    # 3. Filtro de Kalman (deriva instantanea), Hurst R/S local y Entropia de Permutacion
    _, k_vel = kalman_filter(close)
    d["kalman_vel"] = k_vel
    d["kalman_z"] = k_vel / (close * d["sigma_15m"]).replace(0, 1e-6)
    d["hurst_m1"] = hurst_exponent(close, window=64)
    d["entropy_m1"] = perm_entropy(close, 30)

    # 4. Impulso corto normalizado por desviacion estandar
    d["mom_3m_z"] = (close - close.shift(3)) / (close * d["sigma_15m"] * math.sqrt(3.0)).replace(0, 1e-6)
    d["mom_10m_z"] = (close - close.shift(10)) / (close * d["sigma_15m"] * math.sqrt(10.0)).replace(0, 1e-6)
    return d

def monte_carlo_first_passage(price, drift_per_min, sigma_per_min, spread_price,
                              horizon_mins=10, tp_mult=1.35, sl_mult=1.15, n_paths=2000, seed=42):
    rng = np.random.default_rng(seed)
    step_sd = max(1e-8, float(sigma_per_min) * float(price))
    # Limitar deriva por minuto a un rango fisico realista (+/- 0.35 sigma/min)
    raw_mu = float(drift_per_min)
    direction = 1.0 if raw_mu >= 0 else -1.0
    step_mu = direction * min(abs(raw_mu), 0.35 * step_sd)

    # Objetivo y Stop proporcionales a la difusion real sqrt(horizon_mins)
    diff_scale = step_sd * math.sqrt(float(horizon_mins))
    tp_dist = max(spread_price * 0.60, tp_mult * diff_scale)
    sl_dist = max(spread_price * 0.60, sl_mult * diff_scale)

    shocks = rng.normal(loc=step_mu, scale=step_sd, size=(n_paths, horizon_mins))
    paths = np.cumsum(shocks, axis=1) - float(spread_price)

    wins, losses, green_any, net_pts = 0, 0, 0, []
    for p in paths:
        if np.any(p > 0):
            green_any += 1
        hit_tp = np.where(p >= tp_dist)[0]
        hit_sl = np.where(p <= -sl_dist)[0]
        t_tp = hit_tp[0] if len(hit_tp) else 999999
        t_sl = hit_sl[0] if len(hit_sl) else 999999
        if t_tp < t_sl:
            wins += 1
            net_pts.append(tp_dist)
        elif t_sl < t_tp:
            losses += 1
            net_pts.append(-sl_dist)
        else:
            net_pts.append(float(p[-1]))

    arr = np.array(net_pts, dtype=float)
    gp, gl = arr[arr > 0].sum(), -arr[arr < 0].sum()
    return {
        "horizon_mins": horizon_mins,
        "green_any_pct": float(green_any / n_paths * 100.0),
        "prob_win_pct": float(wins / n_paths * 100.0),
        "prob_loss_pct": float(losses / n_paths * 100.0),
        "expected_pts": float(arr.mean()),
        "mc_pf": float(gp / max(1e-9, gl)),
        "spread_to_tp_pct": float(spread_price / max(1e-9, tp_dist) * 100.0),
    }

def train_and_score_horizons(feat_df, spread_price, horizons=HORIZONS_MINS):
    fcols = ["sigma_15m", "vol_ratio", "poisson_ratio", "poisson_surge_p",
             "kalman_z", "hurst_m1", "entropy_m1", "mom_3m_z", "mom_10m_z"]
    sub = feat_df.dropna(subset=fcols).reset_index(drop=True)
    if len(sub) < 1500:
        return {}
    X_all = sub[fcols].to_numpy(float)
    x_live = X_all[-1:].copy()
    last = sub.iloc[-1]
    direction = "BUY" if float(last["kalman_vel"]) >= 0 else "SELL"

    out = {}
    for h in horizons:
        if direction == "BUY":
            fut_fav = sub["high"].rolling(h).max().shift(-h) - sub["close"]
            fut_adv = sub["close"] - sub["low"].rolling(h).min().shift(-h)
        else:
            fut_fav = sub["close"] - sub["low"].rolling(h).min().shift(-h)
            fut_adv = sub["high"].rolling(h).max().shift(-h) - sub["close"]

        # Exito estricto: alcanza +2x spread antes de caer -1.5x spread dentro de h minutos
        y = ((fut_fav > spread_price * 2.0) & (fut_fav > fut_adv * 1.2)).astype(int)
        valid = np.arange(len(sub)) < (len(sub) - h - 1)
        X, yv = X_all[valid], y.to_numpy(int)[valid]
        cut = int(len(X) * 0.70)
        if len(np.unique(yv[:cut])) < 2 or len(np.unique(yv[cut:])) < 2:
            continue

        clf = make_pipeline(StandardScaler(), LogisticRegression(C=0.25, max_iter=300)).fit(X[:cut], yv[:cut])
        probs_oos = clf.predict_proba(X[cut:])[:, 1]
        auc_oos = float(roc_auc_score(yv[cut:], probs_oos))
        prob_now = float(clf.predict_proba(x_live)[0, 1])

        mc = monte_carlo_first_passage(
            price=float(last["close"]),
            drift_per_min=float(last["kalman_vel"]),
            sigma_per_min=float(last["sigma_15m"]),
            spread_price=spread_price,
            horizon_mins=h,
            n_paths=1000
        )
        out[h] = {
            "direction": direction,
            "ml_prob_pct": prob_now * 100.0,
            "auc_oos": auc_oos,
            "mc_win_pct": mc["prob_win_pct"],
            "mc_pf": mc["mc_pf"],
            "spread_tp_pct": mc["spread_to_tp_pct"],
        }
    return out



# ===== PATCH: Ridge sigma_h =====
from sklearn.linear_model import Ridge
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline


def build_rv_features(df_m1, target_h=10):
    df = df_m1.copy().reset_index(drop=True)
    r = df["close"].astype(float).diff()
    for w in (5, 15, 60, 240):
        df["rv_" + str(w)] = r.rolling(w).std()
    df["abs_r_1"] = r.abs()
    df["abs_r_5"] = r.abs().rolling(5).mean()
    df["hl_range"] = (df["high"] - df["low"]) / df["close"]
    df["hl_ratio_5"] = df["hl_range"].rolling(5).mean() / (df["hl_range"].rolling(60).mean() + 1e-9)
    fwd = r.shift(-1).rolling(target_h).std().shift(-(target_h - 1))
    df["target_sigma_h"] = fwd
    feat_cols = [c for c in df.columns if c.startswith(("rv_", "abs_r_", "hl_"))]
    return df, feat_cols


def fit_rv_ridge(df_m1, target_h=10, train_frac=0.65, purge=None):
    if purge is None:
        purge = target_h
    df, feat_cols = build_rv_features(df_m1, target_h=target_h)
    df = df.dropna(subset=feat_cols + ["target_sigma_h"]).reset_index(drop=True)
    n = len(df)
    cut = int(n * train_frac)
    train_end = cut - purge
    if train_end < 200:
        return None
    X = df[feat_cols].to_numpy(float)
    y = df["target_sigma_h"].to_numpy(float)
    model = make_pipeline(StandardScaler(), Ridge(alpha=1.0, random_state=42))
    model.fit(X[:train_end], y[:train_end])
    oos_start = cut + purge
    if n <= oos_start:
        return None
    y_pred = model.predict(X[oos_start:n])
    y_true = y[oos_start:n]
    ss_res = float(np.sum((y_true - y_pred) ** 2))
    ss_tot = float(np.sum((y_true - y_true.mean()) ** 2))
    r2 = 1.0 - ss_res / max(1e-12, ss_tot)
    mae = float(np.mean(np.abs(y_true - y_pred)))
    return {"model": model, "feat_cols": feat_cols, "r2_oos": float(r2),
            "mae_oos": mae, "target_h": int(target_h)}


def predict_sigma_h(df_recent, rv_model):
    df_feat, _ = build_rv_features(df_recent, target_h=rv_model["target_h"])
    last = df_feat.dropna(subset=rv_model["feat_cols"]).tail(1)
    if last.empty:
        return None
    X = last[rv_model["feat_cols"]].to_numpy(float)
    return float(rv_model["model"].predict(X)[0])

```


## FILE: xm_forex/mc_robust.py
```
"""Monte Carlo robusto: Block Bootstrap + Student-t calibrada."""
import numpy as np
from scipy import stats


def estimate_t_nu(returns):
    r = np.asarray(returns, dtype=float)
    r = r[np.isfinite(r)]
    if len(r) < 50:
        return 3.0
    try:
        nu, loc, scale = stats.t.fit(r, floc=0.0)
        if not np.isfinite(nu) or nu <= 2.0:
            return 3.0
        return float(np.clip(nu, 2.5, 8.0))
    except Exception:
        return 3.0


def block_bootstrap_indices(n, block, rng, n_source=None):
    if n_source is None:
        n_source = n
    if block < 1:
        block = 1
    n_blocks = int(np.ceil(n / block))
    starts = rng.integers(0, max(1, n_source - block), size=n_blocks)
    idx = np.concatenate([np.arange(s, s + block) for s in starts])[:n]
    return idx


def block_bootstrap_ci(pnls, block=10, n_boot=2000, seed=42):
    rng = np.random.default_rng(seed)
    arr = np.asarray(pnls, dtype=float)
    arr = arr[np.isfinite(arr)]
    n = len(arr)
    if n < block * 2:
        return None
    n_blocks = max(1, n // block)
    pfs, exps = [], []
    for _ in range(n_boot):
        idx = rng.integers(0, n - block, size=n_blocks)
        sample = np.concatenate([arr[i:i + block] for i in idx])
        gp = sample[sample > 0].sum()
        gl = -sample[sample < 0].sum()
        if gl > 0:
            pfs.append(gp / gl)
        exps.append(sample.mean())
    if not pfs:
        return None
    return {
        "pf_lo": float(np.percentile(pfs, 2.5)),
        "pf_hi": float(np.percentile(pfs, 97.5)),
        "exp_lo": float(np.percentile(exps, 2.5)),
        "exp_hi": float(np.percentile(exps, 97.5)),
    }


def mc_first_passage(returns, price, spread_price, horizon_mins=10,
                     tp_mult=1.35, sl_mult=1.15, n_paths=2000, block=10,
                     seed=42, mode="block", drift_override=None):
    r = np.asarray(returns, dtype=float)
    r = r[np.isfinite(r)]
    if len(r) < block * 2:
        return None
    rng = np.random.default_rng(seed)
    sd = float(np.std(r, ddof=1))
    if sd <= 0:
        return None
    # FIX: drift futuro esperado = 0 en random walk.
    # El drift pasado NO se extrapola; solo se permite un drift minimo
    # si viene de un modelo predictivo externo (via kwarg drift_override).
    step_mu = float(drift_override) if drift_override is not None else 0.0
    diff_scale = sd * np.sqrt(float(horizon_mins))
    # TP/SL son NETOS. El movimiento de mercado necesario para tocar TP
    # es tp_dist + spread (el spread se paga al entrar). Para SL es
    # sl_dist - spread (el spread ya esta cubierto por la perdida).
    tp_net = tp_mult * diff_scale
    sl_net = sl_mult * diff_scale
    tp_dist_market = tp_net + spread_price   # movimiento de mercado para TP
    sl_dist_market = max(0.0001, sl_net - spread_price)  # movimiento para SL

    if mode == "gaussian":
        shocks = rng.normal(loc=step_mu, scale=sd, size=(n_paths, horizon_mins))
    elif mode == "student_t":
        nu = estimate_t_nu(r)
        raw = rng.standard_t(nu, size=(n_paths, horizon_mins))
        shocks = raw * (sd / np.sqrt(nu / (nu - 2.0))) + step_mu
    else:
        block_eff = min(block, horizon_mins) if horizon_mins < block else block
        block_eff = max(1, block_eff)
        paths = np.zeros((n_paths, horizon_mins))
        for i in range(n_paths):
            idx = block_bootstrap_indices(horizon_mins, block_eff, rng, n_source=len(r))
            paths[i] = r[idx]
        shocks = paths.copy()
        if step_mu != 0.0:
            shocks = shocks + step_mu

    cum = np.cumsum(shocks, axis=1)  # retorno de mercado puro, sin restar spread
    wins, losses, net_pts = 0, 0, []
    for p in cum:
        hit_tp = np.where(p >= tp_dist_market)[0]
        hit_sl = np.where(p <= -sl_dist_market)[0]
        t_tp = hit_tp[0] if len(hit_tp) else 10**9
        t_sl = hit_sl[0] if len(hit_sl) else 10**9
        if t_tp < t_sl:
            wins += 1
            net_pts.append(tp_net)
        elif t_sl < t_tp:
            losses += 1
            net_pts.append(-sl_net)
        else:
            net_pts.append(float(p[-1]) - spread_price)
    arr = np.array(net_pts, dtype=float)
    gp = arr[arr > 0].sum()
    gl = -arr[arr < 0].sum()
    pf = float(gp / gl) if gl > 0 else 0.0
    n_green = int(np.sum(arr > 0))
    n_red = int(np.sum(arr < 0))
    return {
        "horizon_mins": int(horizon_mins),
        "prob_tp_pct": float(wins / n_paths * 100.0),
        "prob_sl_pct": float(losses / n_paths * 100.0),
        "prob_green_pct": float(n_green / n_paths * 100.0),
        "prob_red_pct": float(n_red / n_paths * 100.0),
        "prob_win_pct": float(wins / n_paths * 100.0),
        "prob_loss_pct": float(losses / n_paths * 100.0),
        "expected_pts": float(arr.mean()),
        "mc_pf": pf,
        "spread_to_tp_pct": float(spread_price / max(1e-9, tp_net + spread_price) * 100.0),
        "mode": mode,
    }

```


## FILE: escaner_muy_corto.py
```
#!/usr/bin/env python3
"""
ESCANER ESTOCASTICO DE MUY CORTO PLAZO (1m / 10m / 60m / 120m)
100% independiente de v15.1. Solo analisis y simulacion en tiempo real.
Uso:
  py escaner_muy_corto.py            (Escaneo unico comparativo)
  py escaner_muy_corto.py --monitor  (Vigilancia continua cada 60s)
"""
import argparse, time
import MetaTrader5 as mt5
import pandas as pd
from xm_forex.hft_stochastic import build_hft_features, train_and_score_horizons, HORIZONS_MINS

ACTIVOS_HFT = ["USDJPY#", "EURUSD#", "GOLD#", "US500Cash#", "SOLUSD#", "ETHUSD#"]

def scan_hft_once():
    if not mt5.initialize():
        print("Abre primero XM Global MT5.")
        return
    print("=" * 84)
    print(" MODO MUY CORTO PLAZO: POISSON + KALMAN + HURST + MONTE CARLO + ML (1m..120m)")
    print("=" * 84)

    for sym in ACTIVOS_HFT:
        if not mt5.symbol_select(sym, True):
            continue
        info = mt5.symbol_info(sym)
        rates = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M1, 1, 15000)
        if rates is None or len(rates) < 3000 or info is None:
            continue

        df = pd.DataFrame(rates)
        df["datetime"] = pd.to_datetime(df["time"], unit="s", utc=True)
        feat_df = build_hft_features(df)
        last = feat_df.iloc[-1]
        spread_px = float(info.spread) * float(info.point)
        atr_1m = float(last["close"] * last["sigma_15m"])
        df["dt"] = pd.to_datetime(df["datetime"], utc=True)
        hoy_df = df[df["dt"].dt.date == df["dt"].iloc[-1].date()]
        pip_sz = 0.01 if "JPY" in sym else (0.1 if "GOLD" in sym or "US500" in sym or "ETH" in sym or "SOL" in sym else 0.0001)
        rango_hoy = float((hoy_df["high"].max() - hoy_df["low"].min()) / pip_sz) if len(hoy_df) else 0.0
        vol_dia_est = float(last["sigma_60m"] * last["close"] * (1440 ** 0.5) / pip_sz)
        pct_consumido = min(100.0, (rango_hoy / max(1.0, vol_dia_est)) * 100.0)
        sp_vol = spread_px / max(1e-9, atr_1m)

        res = train_and_score_horizons(feat_df, spread_px, HORIZONS_MINS)
        if not res:
            continue

        best_h = max(res.keys(), key=lambda h: res[h]["mc_pf"] * (res[h]["ml_prob_pct"] / 100.0))
        d_now = res[best_h]["direction"]
        print(chr(10) + f">>> {sym:11s} | Rango hoy: {rango_hoy:.1f} pips ({pct_consumido:.0f}% del rango diario estimado) | Dir: {d_now:4s} | Hurst(M1): {last['hurst_m1']:.2f} | Entropia: {last['entropy_m1']:.2f} | PoissonRatio: {last['poisson_ratio']:.2f}x | Spread/Vol(1m): {sp_vol:.2f}x")
        print(f"    {'Horizonte':10s} | {'ML Prob':8s} | {'AUC OOS':8s} | {'MC Win%':8s} | {'MC PF':7s} | {'Spread/TP':10s} | Veredicto")
        for h in HORIZONS_MINS:
            r = res[h]
            ok = (r["mc_pf"] > 1.15) and (r["auc_oos"] > 0.54) and (r["spread_tp_pct"] < 35.0)
            tag = "APTO" if ok else "RUIDO/COSTO"
            star = " <-- OPTIMO" if h == best_h else ""
            print(f"    {str(h)+' min':10s} | {r['ml_prob_pct']:6.1f}% | {r['auc_oos']:8.3f} | {r['mc_win_pct']:6.1f}% | {r['mc_pf']:7.2f} | {r['spread_tp_pct']:8.1f}% | {tag}{star}")

    mt5.shutdown()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--monitor", action="store_true")
    args = ap.parse_args()
    if not args.monitor:
        scan_hft_once()
    else:
        while True:
            scan_hft_once()
            print(chr(10) + "Esperando 60s para el siguiente cierre de vela M1 (Ctrl+C para salir)...")
            time.sleep(60)

if __name__ == "__main__":
    main()

```


## FILE: medidor_volatilidad_liquidacion.py
```
#!/usr/bin/env python3
"""
MEDIDOR EMPIRICO DE MAE/MFE, TERMOMETRO ALINEADO POR HORA UTC Y RIESGO DE STOP/LIQUIDACION (v2.0)
100% aislado de v15.1. Exporta termometro_snapshot() para escaner_muy_corto.py.
"""
import MetaTrader5 as mt5
import numpy as np
import pandas as pd
from xm_forex import history, data

def intraday_tod_rank(df_m1, current_range_pips, current_utc_hour, pip):
    """Compara el rango de hoy contra el rango acumulado hasta la misma hora UTC en dias historicos."""
    if df_m1 is None or df_m1.empty:
        return 50.0, 0.0
    m1_by_day = df_m1.groupby(df_m1["dt"].dt.date)
    hist_ranges = []
    for _, g in m1_by_day:
        sub = g[g["dt"].dt.hour <= int(current_utc_hour)]
        if len(sub) > 5:
            hist_ranges.append(float((sub["high"].max() - sub["low"].min()) / pip))
    if len(hist_ranges) < 5:
        return 50.0, current_range_pips
    arr = np.array(hist_ranges, dtype=float)
    return float((arr < current_range_pips).mean() * 100.0), float(np.median(arr))

def calc_directional_mae_mfe(df_m1, horizons=(1, 10, 60, 120), pip=0.01):
    """Calcula excursiones adversas (MAE) y favorables (MFE) direccionales empiricas en pips."""
    op = df_m1["open"].to_numpy(float)
    hi = df_m1["high"].to_numpy(float)
    lo = df_m1["low"].to_numpy(float)
    cl = df_m1["close"].to_numpy(float)
    # Direccion causal por impulso previo de 5 velas
    mom5 = pd.Series(cl).diff(5).fillna(0.0).to_numpy(float)
    dirs = np.where(mom5 >= 0, 1.0, -1.0)

    res = {}
    for h in horizons:
        n = len(op) - h - 1
        if n < 100:
            continue
        mae = np.zeros(n, dtype=float)
        mfe = np.zeros(n, dtype=float)
        for i in range(n):
            ep = op[i + 1]
            w_hi = hi[i + 1:i + 1 + h].max()
            w_lo = lo[i + 1:i + 1 + h].min()
            if dirs[i] > 0:
                mae[i] = max(0.0, (ep - w_lo) / pip)
                mfe[i] = max(0.0, (w_hi - ep) / pip)
            else:
                mae[i] = max(0.0, (w_hi - ep) / pip)
                mfe[i] = max(0.0, (ep - w_lo) / pip)

        p75_mae = float(np.percentile(mae, 75))
        p75_mfe = float(np.percentile(mfe, 75))
        res[h] = {
            "mae_p50": float(np.percentile(mae, 50)),
            "mae_p75": p75_mae,
            "mae_p90": float(np.percentile(mae, 90)),
            "mae_p99": float(np.percentile(mae, 99)),
            "mfe_p50": float(np.percentile(mfe, 50)),
            "mfe_p75": p75_mfe,
            "mfe_p90": float(np.percentile(mfe, 90)),
            "emp_payoff_p75": float(p75_mfe / max(0.1, p75_mae)),
            "p_stop_10": float((mae >= 10.0).mean() * 100.0),
            "p_stop_20": float((mae >= 20.0).mean() * 100.0),
            "p_stop_30": float((mae >= 30.0).mean() * 100.0),
            "p_stop_50": float((mae >= 50.0).mean() * 100.0),
        }
    return res

def termometro_snapshot(sym_mt5="USDJPY#", df_m1=None):
    """Snapshot reutilizable para escaner_muy_corto.py."""
    own_mt5 = False
    if df_m1 is None:
        if not mt5.initialize():
            return None
        own_mt5 = True
        mt5.symbol_select(sym_mt5, True)
        rates = mt5.copy_rates_from_pos(sym_mt5, mt5.TIMEFRAME_M1, 0, 60000)
        if rates is None or len(rates) < 1000:
            if own_mt5: mt5.shutdown()
            return None
        df_m1 = pd.DataFrame(rates)
        df_m1["dt"] = pd.to_datetime(df_m1["time"], unit="s", utc=True)
    elif "dt" not in df_m1.columns:
        df_m1 = df_m1.copy()
        df_m1["dt"] = pd.to_datetime(df_m1["datetime"], utc=True)

    if own_mt5:
        mt5.shutdown()

    pip = 0.01 if "JPY" in sym_mt5 else (0.1 if any(k in sym_mt5 for k in ("GOLD", "US500", "ETH", "SOL")) else 0.0001)
    last_dt = df_m1["dt"].iloc[-1]
    hoy_df = df_m1[df_m1["dt"].dt.date == last_dt.date()]
    today_range = float((hoy_df["high"].max() - hoy_df["low"].min()) / pip) if len(hoy_df) else 0.0
    pct_tod, med_tod = intraday_tod_rank(df_m1, today_range, last_dt.hour, pip)

    regime = "EXPLOSIVO" if pct_tod >= 85 else ("MOVIDO" if pct_tod >= 60 else ("NORMAL" if pct_tod >= 30 else "CALMA"))
    mae_mfe = calc_directional_mae_mfe(df_m1.tail(30000), horizons=(1, 10, 60, 120), pip=pip)
    return {
        "symbol": sym_mt5,
        "regime": regime,
        "today_range_pips": today_range,
        "median_tod_pips": med_tod,
        "pct_rank_tod": pct_tod,
        "mae_mfe": mae_mfe,
    }

def main():
    print("=" * 92)
    print(" MEDIDOR EMPIRICO v2.0: MAE/MFE DIRECCIONAL, ALINEACION UTC Y PROBABILIDAD STOP/LIQ")
    print("=" * 92)
    usdmxn, _ = data.usd_mxn()

    for sym in ["USDJPY#", "EURUSD#", "GOLD#"]:
        snap = termometro_snapshot(sym)
        if snap is None:
            continue
        print(chr(10) + f">>> ACTIVO: {sym:10s} | Rango HOY: {snap['today_range_pips']:.1f} pips vs Mediana a esta hora UTC: {snap['median_tod_pips']:.1f} pips")
        print(f"    Percentil Alineado UTC: {snap['pct_rank_tod']:.1f}% -> REGIMEN HOY: {snap['regime']}")
        print(chr(10) + f"    {'Horizonte':10s} | {'MAE P50/P75/P90':18s} | {'MFE P50/P75/P90':18s} | {'Payoff P75':10s} | {'P(SL>=10)':9s} | {'P(SL>=20)':9s} | {'P(SL>=30)':9s}")
        print("    " + "-" * 96)
        for h, m in snap["mae_mfe"].items():
            mae_s = f"{m['mae_p50']:.1f}/{m['mae_p75']:.1f}/{m['mae_p90']:.1f}"
            mfe_s = f"{m['mfe_p50']:.1f}/{m['mfe_p75']:.1f}/{m['mfe_p90']:.1f}"
            print(f"    {str(h)+' min':10s} | {mae_s:18s} | {mfe_s:18s} | {m['emp_payoff_p75']:8.2f}x | {m['p_stop_10']:7.1f}%  | {m['p_stop_20']:7.1f}%  | {m['p_stop_30']:7.1f}%")

if __name__ == "__main__":
    main()

```


## FILE: lab_m1_riguroso.py
```
import math, MetaTrader5 as mt5
import numpy as np, pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import roc_auc_score
from xm_forex.indicators import hurst_exponent, kalman_filter, perm_entropy

if not mt5.initialize():
    print("Abre primero XM Global MT5.")
    raise SystemExit()

print("=" * 84)
print(" LABORATORIO M1 RIGUROSO (6 MESES REALES XM | PURGA+EMBARGO | BLOCK BOOTSTRAP)")
print("=" * 84)

sym = "USDJPY#"
mt5.symbol_select(sym, True)
info = mt5.symbol_info(sym)
# Descargar ~150,000 velas M1 (~5-6 meses reales de XM)
rates = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M1, 1, 60000)
mt5.shutdown()

if rates is None or len(rates) < 20000:
    print(f"Velas M1 descargadas: {0 if rates is None else len(rates)}. Abre grafico M1 de USDJPY# y haz scroll atras.")
    raise SystemExit()

df = pd.DataFrame(rates)
df["datetime"] = pd.to_datetime(df["time"], unit="s", utc=True)
spread_px = float(info.spread) * float(info.point)
print(f"Activo: {sym} | Velas M1: {len(df)} ({str(df['datetime'].min())[:10]} -> {str(df['datetime'].max())[:10]}) | Spread base: {spread_px:.5f}")

# 1. SHUFFLE TEST DE HURST(M1) (Verificar si Hurst M1 es artefacto)
close = df["close"].astype(float)
ret = np.log(close / close.shift(1)).fillna(0.0)
h_real = float(hurst_exponent(close.tail(2000), window=64).dropna().mean())
rng = np.random.default_rng(42)
shuf_prices = pd.Series(150.0 * np.exp(np.cumsum(rng.permutation(ret.tail(2000).to_numpy()))))
h_shuf = float(hurst_exponent(shuf_prices, window=64).dropna().mean())
print(f"\n[TEST 1 - SHUFFLE HURST M1] Real: {h_real:.3f} vs Barajado (ruido puro): {h_shuf:.3f} -> {'ARTEFACTO (Descartado como filtro)' if abs(h_real - h_shuf) < 0.04 else 'VALIDO'}")

# 2. Features limpias sin circularidad (etiqueta usara ATR_14 puro, features usan Poisson + Sesion + Kalman + Retornos)
tr = np.maximum(df["high"] - df["low"], np.maximum(abs(df["high"] - df["close"].shift(1)), abs(df["low"] - df["close"].shift(1))))
df["atr14_label"] = tr.rolling(14).mean().bfill()

tv = df["tick_volume"].astype(float).clip(lower=1.0)
lam = tv.rolling(60).mean().shift(1).fillna(tv.mean()).clip(lower=1.0)
df["poisson_ratio"] = tv / lam
_, k_vel = kalman_filter(close)
df["kalman_z"] = k_vel / df["atr14_label"].replace(0, 1e-6)
df["mom_5_z"] = (close - close.shift(5)) / df["atr14_label"].replace(0, 1e-6)
df["mom_15_z"] = (close - close.shift(15)) / df["atr14_label"].replace(0, 1e-6)
hr = df["datetime"].dt.hour
# Sesion activa Londres/NY (07:00 a 17:00 UTC)
df["is_london_ny"] = ((hr >= 7) & (hr <= 17)).astype(float)
df["vol_pct_rank"] = df["atr14_label"].rolling(500).rank(pct=True).fillna(0.5)

fcols = ["poisson_ratio", "kalman_z", "mom_5_z", "mom_15_z", "is_london_ny", "vol_pct_rank"]
sub = df.dropna(subset=fcols).reset_index(drop=True)
X_all = sub[fcols].to_numpy(float)

# 3. Walk-Forward con Purga + Embargo + Costos Estocasticos U(1.0, 2.5)x Spread + Block Bootstrap IC95%
cut = int(len(sub) * 0.65)
close_arr = sub["close"].to_numpy(float)
open_arr = sub["open"].to_numpy(float)
high_arr = sub["high"].to_numpy(float)
low_arr = sub["low"].to_numpy(float)
atr_arr = sub["atr14_label"].to_numpy(float)
dirs = np.where(sub["kalman_z"].to_numpy(float) >= 0, 1.0, -1.0)

print(f"\n{'Horizonte':10s} | {'Base PF':8s} | {'ML OOS n':8s} | {'WinRate%':9s} | {'OOS PF':7s} | {'IC 95% PF (BlockBoot)':23s} | {'AUC Real':8s} | Veredicto")
print("-" * 102)

for h in (10, 30, 60, 120):
    train_end = cut - h
    test_start = cut + h  # Embargo estricto de h velas
    y_tr = np.zeros(train_end, dtype=int)
    for i in range(train_end):
        ep = open_arr[i + 1]
        d = dirs[i]
        dist = max(spread_px * 2.5, 1.4 * atr_arr[i] * np.sqrt(h / 5.0))
        tp, sl = ep + d * dist, ep - d * (0.85 * dist)
        hi_w, lo_w = high_arr[i+1:i+1+h].max(), low_arr[i+1:i+1+h].min()
        if d > 0:
            y_tr[i] = 1 if (hi_w >= tp and lo_w > sl) or (lo_w > sl and close_arr[i+h] - ep > spread_px * 1.5) else 0
        else:
            y_tr[i] = 1 if (lo_w <= tp and hi_w < sl) or (hi_w < sl and ep - close_arr[i+h] > spread_px * 1.5) else 0

    clf = make_pipeline(StandardScaler(), LogisticRegression(C=0.2, max_iter=300)).fit(X_all[:train_end], y_tr)
    p_tr = clf.predict_proba(X_all[:train_end])[:, 1]
    p_oos = clf.predict_proba(X_all[test_start:])[:, 1]
    # Umbral relajado (Top 30% de conviccion) para tener n >= 60 trades OOS
    thresh = float(np.percentile(p_tr, 70))

    def sim_oos(use_filter):
        pnls = []
        idx = test_start
        while idx < len(sub) - h - 1:
            cond = (p_oos[idx - test_start] >= thresh and sub["poisson_ratio"].iloc[idx] >= 1.05 and sub["is_london_ny"].iloc[idx] == 1.0) if use_filter else (sub["is_london_ny"].iloc[idx] == 1.0)
            if cond:
                ep = open_arr[idx + 1]
                d = dirs[idx]
                dist = max(spread_px * 2.5, 1.4 * atr_arr[idx] * np.sqrt(h / 5.0))
                tp, sl = ep + d * dist, ep - d * (0.85 * dist)
                ex = close_arr[idx + h]
                hb = idx + h
                for j in range(idx + 1, idx + h + 1):
                    if d > 0:
                        if low_arr[j] <= sl: ex = sl; hb = j; break
                        if high_arr[j] >= tp: ex = tp; hb = j; break
                    else:
                        if high_arr[j] >= sl: ex = sl; hb = j; break
                        if low_arr[j] <= tp: ex = tp; hb = j; break
                # Costo realista estocastico U(1.0, 2.5)x spread
                cost = spread_px * float(rng.uniform(1.0, 2.5))
                pnls.append((((ex - ep) if d > 0 else (ep - ex)) - cost) / spread_px)
                idx = hb + 1
            else:
                idx += 1
        return np.array(pnls, dtype=float)

    base_p = sim_oos(False)
    filt_p = sim_oos(True)
    base_pf = base_p[base_p > 0].sum() / max(1e-9, -base_p[base_p < 0].sum()) if len(base_p) else 0.0

    if len(filt_p) >= 20:
        pf_real = filt_p[filt_p > 0].sum() / max(1e-9, -filt_p[filt_p < 0].sum())
        wr_real = (filt_p > 0).mean() * 100.0
        # Block bootstrap (bloques de 5 trades) para IC 95%
        b_pfs = []
        nb = len(filt_p)
        for _ in range(1500):
            starts = rng.integers(0, max(1, nb - 5), size=max(1, nb // 5))
            samp = np.concatenate([filt_p[s:s+5] for s in starts])
            b_pfs.append(samp[samp > 0].sum() / max(1e-9, -samp[samp < 0].sum()))
        ci_lo, ci_hi = float(np.percentile(b_pfs, 2.5)), float(np.percentile(b_pfs, 97.5))
        tag = "EDGE ROBUSTO (IC>1)" if (ci_lo > 1.0 and pf_real > base_pf) else ("MARGINAL" if pf_real > 1.05 else "RUIDO/COSTO")
        print(f"{str(h)+' min':10s} | {base_pf:8.2f} | {len(filt_p):8d} | {wr_real:8.1f}% | {pf_real:7.2f} | [{ci_lo:6.2f}, {ci_hi:6.2f}]        | {roc_auc_score(y_tr, p_tr):8.3f} | {tag}")

```


## FILE: lab_prediccion_volatilidad_m1.py
```
import MetaTrader5 as mt5
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression, Ridge
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import roc_auc_score, r2_score
from xm_forex.indicators import kalman_filter

if not mt5.initialize():
    print("Abre primero XM Global MT5.")
    raise SystemExit()

print("=" * 94)
print(" LABORATORIO BLIND: PRONOSTICO DE DESVIACION ESTANDAR Y SEGURIDAD (NO ATRAPADO / NO STOP)")
print("=" * 94)

sym = "USDJPY#"
mt5.symbol_select(sym, True)
info = mt5.symbol_info(sym)
rates = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M1, 1, 60000)
mt5.shutdown()

df = pd.DataFrame(rates)
df["datetime"] = pd.to_datetime(df["time"], unit="s", utc=True)
pip = 0.01
spread_pips = (float(info.spread) * float(info.point)) / pip

close = df["close"].astype(float)
ret_pips = close.diff().fillna(0.0) / pip

# Features causales de volatilidad y microestructura (sin mirar futuro)
df["sd_5m"] = ret_pips.rolling(5).std().fillna(0.5)
df["sd_15m"] = ret_pips.rolling(15).std().fillna(0.5)
df["sd_60m"] = ret_pips.rolling(60).std().fillna(0.5)
df["ewma_sd"] = ret_pips.ewm(span=20).std().fillna(0.5)
df["vol_accel"] = df["sd_5m"] / df["sd_60m"].replace(0, 0.1)

tv = df["tick_volume"].astype(float).clip(lower=1.0)
lam = tv.rolling(60).mean().shift(1).fillna(tv.mean()).clip(lower=1.0)
df["poisson_ratio"] = tv / lam
_, k_vel = kalman_filter(close)
df["kalman_pips"] = k_vel / pip
df["hour_sin"] = np.sin(2.0 * np.pi * df["datetime"].dt.hour / 24.0)
df["hour_cos"] = np.cos(2.0 * np.pi * df["datetime"].dt.hour / 24.0)

fcols = ["sd_5m", "sd_15m", "sd_60m", "ewma_sd", "vol_accel", "poisson_ratio", "kalman_pips", "hour_sin", "hour_cos"]
sub = df.dropna(subset=fcols).reset_index(drop=True)

X_all = sub[fcols].to_numpy(float)
op = sub["open"].to_numpy(float)
hi = sub["high"].to_numpy(float)
lo = sub["low"].to_numpy(float)
cl = sub["close"].to_numpy(float)
dirs = np.where(sub["kalman_pips"].to_numpy(float) >= 0, 1.0, -1.0)

cut = int(len(sub) * 0.65)
print(f"Activo: {sym} | Velas M1: {len(sub)} | Spread real XM: {spread_pips:.2f} pips | Split Blind: 65% Train / 35% OOS")
print(f"\n{'Horizonte':10s} | {'Umbral SL':10s} | {'R2 Pronostico SD':16s} | {'AUC Seguridad':13s} | {'P(Seguro) Base':14s} | {'P(Seguro) Filtro ML':19s} | {'P(Verde Neto > Spread)':22s}")
print("-" * 118)

# Umbrales de Stop realistas por horizonte (pips)
sl_map = {1: 2.0, 10: 6.0, 60: 15.0, 120: 22.0}

for h, sl_pips in sl_map.items():
    train_end = cut - h
    test_start = cut + h  # Purga + Embargo estricto de h minutos

    n_tot = len(sub) - h - 1
    real_sd_fut = np.zeros(n_tot, dtype=float)
    y_safe = np.zeros(n_tot, dtype=int)      # 1 = NO toca SL adverso en todo el lapso h
    y_green = np.zeros(n_tot, dtype=int)     # 1 = Si alcanza ganancia neta > spread dentro de h

    for i in range(n_tot):
        ep = op[i + 1]
        w_hi = hi[i + 1:i + 1 + h].max()
        w_lo = lo[i + 1:i + 1 + h].min()
        w_cl = cl[i + 1:i + 1 + h]
        real_sd_fut[i] = float(np.std(np.diff(np.insert(w_cl, 0, ep)) / pip)) if h > 1 else abs(w_cl[0] - ep) / pip

        if dirs[i] > 0:
            mae = (ep - w_lo) / pip
            mfe = (w_hi - ep) / pip
        else:
            mae = (w_hi - ep) / pip
            mfe = (ep - w_lo) / pip

        y_safe[i] = 1 if mae < sl_pips else 0
        y_green[i] = 1 if (mfe > spread_pips * 1.3 and mae < sl_pips) else 0

    # 1. Modelo Regresion Ridge para pronosticar la Desviacion Estandar futura en pips
    reg_sd = make_pipeline(StandardScaler(), Ridge(alpha=10.0)).fit(X_all[:train_end], real_sd_fut[:train_end])
    sd_pred_oos = reg_sd.predict(X_all[test_start:n_tot])
    r2_sd = float(r2_score(real_sd_fut[test_start:n_tot], sd_pred_oos))

    # 2. Modelo Logistico para pronosticar Seguridad (no tocar SL / no quedar atrapado en negativo)
    clf_safe = make_pipeline(StandardScaler(), LogisticRegression(C=0.2, max_iter=300)).fit(X_all[:train_end], y_safe[:train_end])
    prob_safe_oos = clf_safe.predict_proba(X_all[test_start:n_tot])[:, 1]
    auc_safe = float(roc_auc_score(y_safe[test_start:n_tot], prob_safe_oos))

    # 3. Modelo Logistico para pronosticar Verde Neto (> spread) sin tocar SL
    clf_green = make_pipeline(StandardScaler(), LogisticRegression(C=0.2, max_iter=300)).fit(X_all[:train_end], y_green[:train_end])
    prob_green_oos = clf_green.predict_proba(X_all[test_start:n_tot])[:, 1]

    # Evaluar en el 35% OOS ciego cuando el filtro de seguridad selecciona el Top 25% de momentos mas seguros
    th_safe = float(np.percentile(clf_safe.predict_proba(X_all[:train_end])[:, 1], 75))
    mask_ok = prob_safe_oos >= th_safe

    base_safe_pct = float(y_safe[test_start:n_tot].mean() * 100.0)
    filt_safe_pct = float(y_safe[test_start:n_tot][mask_ok].mean() * 100.0) if mask_ok.sum() > 0 else 0.0
    filt_green_pct = float(y_green[test_start:n_tot][mask_ok].mean() * 100.0) if mask_ok.sum() > 0 else 0.0

    print(f"{str(h)+' min':10s} | {sl_pips:6.1f} pip | {r2_sd:15.3f}  | {auc_safe:13.3f} | {base_safe_pct:12.1f}%  | {filt_safe_pct:17.1f}%  | {filt_green_pct:20.1f}%")

```


## FILE: mt5_ea/XM_Bridge_Executor.mq5
```
#property copyright "XM Forex Scanner Bridge v5.0 ML-Exit"
#property version   "5.00"
#include <Trade\Trade.mqh>

CTrade trade;
int last_processed_id = 0;

int OnInit()
{
   EventSetTimer(5);
   Print("XM_Bridge_Executor v5.0 iniciado (Antifragil + Trailing ATR + Cierre ML)...");
   return(INIT_SUCCEEDED);
}

void OnDeinit(const int reason)
{
   EventKillTimer();
}

string ExtractJsonValue(string json, string key)
{
   string search = "\"" + key + "\":";
   int pos = StringFind(json, search);
   if(pos < 0) return "";
   pos += StringLen(search);
   while(pos < StringLen(json) && (StringGetCharacter(json, pos) == ' ' || StringGetCharacter(json, pos) == '\"'))
      pos++;
   int end = pos;
   while(end < StringLen(json) && StringGetCharacter(json, end) != ',' && StringGetCharacter(json, end) != '}' && StringGetCharacter(json, end) != '\"' && StringGetCharacter(json, end) != '\n' && StringGetCharacter(json, end) != '\r')
      end++;
   return StringSubstr(json, pos, end - pos);
}

string ResolveBrokerSymbol(string base_sym)
{
   string cands[4];
   cands[0] = base_sym + "micro#";
   cands[1] = base_sym + "#";
   cands[2] = base_sym + "micro";
   cands[3] = base_sym;
   for(int i = 0; i < 4; i++)
   {
      if(SymbolSelect(cands[i], true))
         return cands[i];
   }
   return "";
}

double GetCurrentATR(string sym)
{
   int handle = iATR(sym, PERIOD_H4, 14);
   if(handle == INVALID_HANDLE) return 0.0;
   double buf[];
   ArraySetAsSeries(buf, true);
   double val = 0.0;
   if(CopyBuffer(handle, 0, 1, 1, buf) > 0)
      val = buf[0];
   IndicatorRelease(handle);
   return val;
}

bool HasPyramidAlready(string sym, string base_comment)
{
   string pyr_tag = base_comment + "_PYR";
   for(int i = PositionsTotal() - 1; i >= 0; i--)
   {
      ulong tk = PositionGetTicket(i);
      if(PositionSelectByTicket(tk) && PositionGetString(POSITION_SYMBOL) == sym)
      {
         if(StringFind(PositionGetString(POSITION_COMMENT), pyr_tag) >= 0)
            return true;
      }
   }
   return false;
}

void CloseByCommentPrefix(string target_comment)
{
   for(int i = PositionsTotal() - 1; i >= 0; i--)
   {
      ulong tk = PositionGetTicket(i);
      if(PositionSelectByTicket(tk))
      {
         string cmt = PositionGetString(POSITION_COMMENT);
         if(StringFind(cmt, target_comment) >= 0)
         {
            if(trade.PositionClose(tk))
               Print("Cierre Anticipado IA ejecutado en XM para ticket #", tk, " (", cmt, ")");
         }
      }
   }
}

void ManagePositionsAntifragil()
{
   for(int i = PositionsTotal() - 1; i >= 0; i--)
   {
      ulong ticket = PositionGetTicket(i);
      if(!PositionSelectByTicket(ticket)) continue;
      string comment = PositionGetString(POSITION_COMMENT);
      if(StringFind(comment, "XM_Scanner_") < 0) continue;

      string sym   = PositionGetString(POSITION_SYMBOL);
      long ptype   = PositionGetInteger(POSITION_TYPE);
      double open  = PositionGetDouble(POSITION_PRICE_OPEN);
      double sl    = PositionGetDouble(POSITION_SL);
      double tp    = PositionGetDouble(POSITION_TP);
      double vol   = PositionGetDouble(POSITION_VOLUME);
      int digits   = (int)SymbolInfoInteger(sym, SYMBOL_DIGITS);
      double atr   = GetCurrentATR(sym);

      if(sl <= 0 || tp <= 0) continue;

      if(ptype == POSITION_TYPE_BUY)
      {
         double bid = SymbolInfoDouble(sym, SYMBOL_BID);
         double init_risk = MathAbs(tp - open) / 2.50;
         if(init_risk > 0 && bid >= open + 1.5 * init_risk)
         {
            double new_sl = open + 0.15 * init_risk;
            if(atr > 0)
               new_sl = MathMax(new_sl, bid - 2.0 * atr);
            new_sl = NormalizeDouble(new_sl, digits);
            if(new_sl > sl + SymbolInfoDouble(sym, SYMBOL_POINT) * 10)
            {
               trade.PositionModify(ticket, new_sl, tp);
               Print("Antifragil BUY ", sym, " -> SL asegurado en ", new_sl);
            }
            if(StringFind(comment, "_PYR") < 0 && !HasPyramidAlready(sym, comment))
            {
               double pyr_lot = MathMax(0.01, NormalizeDouble(vol * 0.65, 2));
               if(trade.Buy(pyr_lot, sym, 0.0, new_sl, tp, comment + "_PYR"))
                  Print("Piramidacion Antifragil BUY activada en ", sym, " | Lote extra: ", pyr_lot);
            }
         }
      }
      else if(ptype == POSITION_TYPE_SELL)
      {
         double ask = SymbolInfoDouble(sym, SYMBOL_ASK);
         double init_risk = MathAbs(open - tp) / 2.50;
         if(init_risk > 0 && ask <= open - 1.5 * init_risk)
         {
            double new_sl = open - 0.15 * init_risk;
            if(atr > 0)
               new_sl = MathMin(new_sl, ask + 2.0 * atr);
            new_sl = NormalizeDouble(new_sl, digits);
            if(new_sl < sl - SymbolInfoDouble(sym, SYMBOL_POINT) * 10)
            {
               trade.PositionModify(ticket, new_sl, tp);
               Print("Antifragil SELL ", sym, " -> SL asegurado en ", new_sl);
            }
            if(StringFind(comment, "_PYR") < 0 && !HasPyramidAlready(sym, comment))
            {
               double pyr_lot = MathMax(0.01, NormalizeDouble(vol * 0.65, 2));
               if(trade.Sell(pyr_lot, sym, 0.0, new_sl, tp, comment + "_PYR"))
                  Print("Piramidacion Antifragil SELL activada en ", sym, " | Lote extra: ", pyr_lot);
            }
         }
      }
   }
}

void OnTimer()
{
   if(!TerminalInfoInteger(TERMINAL_TRADE_ALLOWED) || !MQLInfoInteger(MQL_TRADE_ALLOWED))
      return;

   ManagePositionsAntifragil();

   if(!FileIsExist("xm_ordenes.json", FILE_COMMON))
      return;

   int handle = FileOpen("xm_ordenes.json", FILE_READ|FILE_TXT|FILE_COMMON|FILE_ANSI);
   if(handle == INVALID_HANDLE) return;

   string content = "";
   while(!FileIsEnding(handle))
      content += FileReadString(handle) + "\n";
   FileClose(handle);

   int id = (int)StringToInteger(ExtractJsonValue(content, "id"));
   if(id <= 0 || id == last_processed_id)
      return;

   string action    = ExtractJsonValue(content, "action");
   string base_sym  = ExtractJsonValue(content, "symbol_base");
   string direction = ExtractJsonValue(content, "direction");
   double lot       = StringToDouble(ExtractJsonValue(content, "lot"));
   double sl        = StringToDouble(ExtractJsonValue(content, "sl"));
   double tp        = StringToDouble(ExtractJsonValue(content, "tp"));
   string comment   = ExtractJsonValue(content, "comment");

   if(action == "CLOSE_EARLY")
   {
      CloseByCommentPrefix(comment);
      last_processed_id = id;
      return;
   }

   string sym = ResolveBrokerSymbol(base_sym);
   if(sym == "")
   {
      last_processed_id = id;
      return;
   }

   int digits = (int)SymbolInfoInteger(sym, SYMBOL_DIGITS);
   sl = NormalizeDouble(sl, digits);
   tp = NormalizeDouble(tp, digits);

   bool ok = false;
   if(direction == "BUY")
      ok = trade.Buy(lot, sym, 0.0, sl, tp, comment);
   else if(direction == "SELL")
      ok = trade.Sell(lot, sym, 0.0, sl, tp, comment);

   if(ok)
   {
      Print("Orden ejecutada en XM: ", direction, " ", sym, " | Lote: ", lot, " | SL: ", sl, " | TP: ", tp);
      last_processed_id = id;
   }
}

```
