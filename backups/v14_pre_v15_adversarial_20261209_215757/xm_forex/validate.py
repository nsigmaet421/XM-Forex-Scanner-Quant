# Orquestador Etapa 5: backtest -> walk-forward -> stress -> Monte Carlo -> puertas.
# v6.0.0: backtest de cartera compartida + cache incremental con control de frescura.
import copy
from datetime import datetime, timezone
import pandas as pd
from . import data, history, reports
from .backtest import run_portfolio_backtest, build_features
from .ml_filter import extract_ml_features, train_meta_model, predict_win_prob
from .decide import decide
from .history import INCREMENTAL_SIZE, MAX_CACHE_AGE_BUSINESS_DAYS
from .montecarlo import run_montecarlo
from .settings import load_config
from .walkforward import split_windows

MIN_BARS_FAST = 300


def _hist(pair, interval, size, refresh):
    # Devuelve historia local. Si esta fresca, NO gasta creditos.
    # Si esta vieja (> 3 dias habiles), pide solo 30 velas y hace merge.
    df = None
    try:
        df = history.load_history(pair, interval)
    except Exception:
        df = None

    if df is None or len(df) == 0:
        try:
            history.download_history(pair, interval, size, merge=False)
        except Exception as e:
            print("  [error] download " + pair + " " + interval + ": " + str(e))
            return pd.DataFrame()
        df = history.load_history(pair, interval)
        df.attrs["interval"] = interval
        return df

    if len(df) < MIN_BARS_FAST:
        # Cache corto (por ejemplo, primera ejecucion): completar historia.
        try:
            df = history.download_history(pair, interval, size, merge=True)
        except Exception as e:
            print("   [aviso] no se pudo completar el cache: " + str(e))
        df = df.copy()
        df.attrs["interval"] = interval
        return df

    age = history.business_days_since(df["datetime"].max())

    if not refresh and age <= MAX_CACHE_AGE_BUSINESS_DAYS:
        print("   cache local fresco: " + str(len(df)) + " velas " + interval)
        df.attrs["interval"] = interval
        return df

    print("   cache con " + str(age) + " dias habiles; actualizando...")
    tf_secs = {"15min": 900, "1h": 3600, "4h": 14400, "1day": 86400}.get(interval, 14400)
    try:
        last = pd.Timestamp(df["datetime"].max())
        if last.tzinfo is None:
            last = last.tz_localize("UTC")
        gap_days = (pd.Timestamp.now(tz="UTC") - last).total_seconds() / 86400.0
        missing = max(1, int(gap_days * 86400.0 / tf_secs))
        if missing > 2 * INCREMENTAL_SIZE:
            # Hueco grande: una descarga completa fusionada evita dejar un agujero.
            print("   hueco de ~" + str(missing) + " velas; descarga completa + merge...")
            df = history.download_history(pair, interval, size, merge=True)
        else:
            df = history.update_history(pair, interval, INCREMENTAL_SIZE)
    except Exception as e:
        print("   [aviso] no se pudo actualizar: " + str(e) + ". Se usa el cache.")

    if df is None:
        return pd.DataFrame()

    df = df.copy()
    df.attrs["interval"] = interval
    return df


def _stress_cfg(cfg, factor):
    c = copy.deepcopy(cfg)
    c.setdefault("costs", {})
    for k in ("spread_pips_est", "slippage_pips_est"):
        c["costs"][k] = float(c["costs"].get(k, 0.0)) * factor
    return c


def run_validation(pairs=None, test_frac=0.30, n_windows=4, n_paths=2000, block=10,
                   seed=42, cost_stress=2.0, refresh=False, hist_size=5000, cfg=None,
                   write_report=True):
    cfg = cfg or load_config()
    start = float(cfg["account"]["starting_balance_mxn"])
    pairs = pairs or cfg["market"]["pairs"]
    tf_fast = cfg["market"].get("tf_fast", "4h")
    tf_slow = cfg["market"].get("tf_slow", "1day")
    slow_size = int(cfg["market"].get("backtest_outputsize_slow", max(200, hist_size // 4)))

    print("Etapa 5 - validacion (cartera compartida). Mode=" + str(cfg.get("mode"))
          + " | Pares: " + ", ".join(pairs)
          + " | TF: " + str(tf_fast) + "/" + str(tf_slow))

    usdmxn, fx_live = data.usd_mxn()
    print("USD/MXN = " + str(usdmxn) + (" (real)" if fx_live else " (FALLBACK)"))

    frames = {}
    coverage = []
    warn = None
    cfg_stress = _stress_cfg(cfg, cost_stress)

    for pair in pairs:
        print("-> " + pair)
        d_fast = _hist(pair, tf_fast, hist_size, refresh)
        d_slow = _hist(pair, tf_slow, slow_size, refresh)

        if d_fast.empty or d_slow.empty:
            print("   sin historia, se omite")
            continue

        frm = str(pd.to_datetime(d_fast["datetime"]).min())[:16]
        to = str(pd.to_datetime(d_fast["datetime"]).max())[:16]
        coverage.append({
            "pair": pair,
            "tf_fast": tf_fast,
            "bars_fast": int(len(d_fast)),
            "tf_slow": tf_slow,
            "bars_slow": int(len(d_slow)),
            "from": frm,
            "to": to
        })

        if len(d_fast) < MIN_BARS_FAST and warn is None:
            warn = "historia rapida insuficiente (<" + str(MIN_BARS_FAST) + " velas)"

        frames[pair] = (d_fast, d_slow)

    if not frames:
        return {
            "ok": False,
            "generated_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "reason": "sin historia util para ningun par.",
            "coverage": coverage,
            "coverage_warning": warn
        }

    # Entrenar Meta-Modelo ML solo con datos In-Sample (primer 70%) para evitar look-ahead
    if cfg.get("strategy", {}).get("use_ml_filter", False):
        cfg_raw = copy.deepcopy(cfg)
        cfg_raw["strategy"]["use_ml_filter"] = False
        raw_port = run_portfolio_backtest(list(frames.keys()), frames, usdmxn, cfg=cfg_raw, fast_interval=tf_fast, slow_interval=tf_slow)
        rt = raw_port["trades"]
        if len(rt) >= 60:
            t_col = pd.to_datetime(rt["exit_ts"], utc=True)
            cut_ts = t_col.quantile(1.0 - test_frac)
            in_t = rt[t_col < cut_ts].copy()
            # Reconstruir features por trade In-Sample
            feat_map = {}
            for p_name, (df_f, df_s) in frames.items():
                fm = build_features(p_name, df_f, df_s, cfg_raw, tf_fast, tf_slow)
                for idx_r in range(len(fm) - 1):
                    ts_next = str(fm.iloc[idx_r + 1]["datetime"])
                    row_r = fm.iloc[idx_r]
                    f_dict = {
                        "close": row_r["close"], "ema20": row_r["ema_fast"],
                        "ema200": row_r.get("ema200", row_r["close"]), "atr": row_r["atr"],
                        "atr_ratio": row_r.get("atr_ratio", 1.0), "adx": row_r.get("adx", 25.0),
                        "rsi": row_r["rsi"], "zscore": row_r.get("zscore", 0.0), "kalman_vel": row_r.get("kalman_vel", 0.0), "ou_hl": row_r.get("ou_hl", 15.0)
                    }
                    feat_map[(p_name, ts_next)] = f_dict
            rows_ml = []
            for _, tr in in_t.iterrows():
                fd = feat_map.get((tr["pair"], str(tr["entry_ts"])))
                if fd:
                    ex = extract_ml_features(fd, tr["direction"], tr["entry_ts"])
                    ex["pnl_mxn"] = float(tr["pnl_mxn"])
                    rows_ml.append(ex)
            if len(rows_ml) >= 40:
                clf = train_meta_model(pd.DataFrame(rows_ml), save=True)
                if clf is not None:
                    print("   [ML Meta-Labeling] Modelo Regresion Logistica v7 entrenado con " + str(len(rows_ml)) + " trades In-Sample.")

    portfolio = run_portfolio_backtest(
        list(frames.keys()), frames, usdmxn, cfg=cfg,
        fast_interval=tf_fast, slow_interval=tf_slow
    )
    portfolio_stress = run_portfolio_backtest(
        list(frames.keys()), frames, usdmxn, cfg=cfg_stress,
        fast_interval=tf_fast, slow_interval=tf_slow
    )

    all_trades = portfolio["trades"]
    all_stress = portfolio_stress["trades"]
    per_pair = portfolio["per_pair"]

    for item in per_pair:
        m = item.get("metrics") or {}
        print(
            "   " + str(item.get("pair")) + ": trades " + str(m.get("trades", 0))
            + " | PF " + reports.fmt(m.get("profit_factor"))
            + " | expectancy $" + reports.fmt(m.get("expectancy_mxn")) + " MXN"
        )

    if len(all_trades) == 0:
        return {
            "ok": False,
            "generated_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "reason": "el backtester de cartera no genero ninguna operacion.",
            "coverage": coverage,
            "coverage_warning": warn,
            "per_pair": per_pair
        }

    wf = split_windows(all_trades, start, test_frac=test_frac, n_windows=n_windows)
    wf_stress = split_windows(all_stress, start, test_frac=test_frac, n_windows=n_windows)

    mc = run_montecarlo(
        all_trades,
        start_balance=start,
        max_daily_loss_pct=float(cfg["risk"].get("max_daily_loss_pct", 2.0)),
        ruin_pct=50.0,
        n_paths=n_paths,
        block=block,
        seed=seed
    )

    res = {
        "ok": True,
        "generated_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "usdmxn": usdmxn,
        "fx_live": fx_live,
        "coverage": coverage,
        "coverage_warning": warn,
        "cost_stress": cost_stress,
        "test_frac": test_frac,
        "portfolio": True,
        "portfolio_stats": portfolio.get("stats", {}),
        "portfolio_metrics": portfolio.get("metrics", {}),
        "per_pair": per_pair,
        "in_sample": wf["in_sample"],
        "oos": wf["holdout"],
        "oos_windows": wf["windows"],
        "stress_oos": wf_stress["holdout"],
        "montecarlo": mc
    }

    res["gates"] = reports.evaluate_gates(res, cfg)

    if write_report:
        p = reports.save_report(reports.build_markdown(res, cfg))
        res["report_path"] = str(p)
        print("")
        print("Reporte: " + str(p))

    print("")
    print("VEREDICTO: " + res["gates"]["verdict"])
    for label, ok in res["gates"]["gates"]:
        print("  [" + ("PASS" if ok else "FAIL") + "] " + label)

    return res
