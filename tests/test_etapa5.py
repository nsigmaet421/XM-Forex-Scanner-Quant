# Pruebas de fontaneria con datos SINTETICOS. Valida el CODIGO, no la rentabilidad.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
from xm_forex import reports, risk
from xm_forex.decide import decide
from xm_forex.montecarlo import run_montecarlo, trades_per_day
from xm_forex.walkforward import detect_pnl_col, metrics_from_trades, split_windows

START = 3000.0


def synth(n=120, seed=11, wr=0.5, freq="6h"):
    rng = np.random.default_rng(seed)
    ts = pd.date_range("2025-01-01", periods=n, freq=freq, tz="UTC")
    pnl = np.where(rng.random(n) < wr, rng.uniform(8, 30, n), -rng.uniform(10, 20, n))
    return pd.DataFrame({"pair": "EUR/USD", "exit_ts": ts, "pnl_mxn": pnl})


def test_detect():
    assert detect_pnl_col(synth(5)) == "pnl_mxn"
    assert metrics_from_trades(synth(10), START)["trades"] == 10
    print("OK detect")


def test_extremos():
    m = metrics_from_trades(synth(50, wr=1.0), START)
    assert m["win_rate_pct"] == 100.0 and m["max_drawdown_pct"] == 0.0

    m2 = metrics_from_trades(synth(50, wr=0.0), START)
    assert m2["profit_factor"] == 0.0 and m2["max_drawdown_pct"] > 0
    print("OK extremos")


def test_wf_cronologico():
    t = synth(100)
    r = split_windows(t, START, test_frac=0.3, n_windows=4)

    assert r["in_sample"]["trades"] + r["holdout"]["trades"] == 100
    assert len(r["windows"]) == 4

    cut = pd.Timestamp(r["cut"])
    assert pd.to_datetime(t.iloc[:70]["exit_ts"]).max() <= cut
    assert pd.to_datetime(r["oos_trades"]["exit_ts"]).min() >= cut
    print("OK wf cronologico")


def test_mc_insuficiente():
    r = run_montecarlo(synth(10), START)
    assert r["ok"] is False
    print("OK MC rechaza muestra pequena")


def test_mc_reproducible():
    t = synth(200)
    a = run_montecarlo(t, START, n_paths=150, block=10, seed=42)
    b = run_montecarlo(t, START, n_paths=150, block=10, seed=42)

    assert a["ok"] and a["final_equity_p50"] == b["final_equity_p50"]
    assert a["final_equity_p5"] <= a["final_equity_p50"] <= a["final_equity_p95"]
    assert 0 <= a["prob_ruin_pct"] <= 100
    print("OK MC reproducible")


def test_mc_limite_diario():
    t = synth(120, wr=0.0)
    r = run_montecarlo(
        t, START,
        max_daily_loss_pct=2.0,
        ruin_pct=50.0,
        n_paths=50,
        block=8,
        seed=3
    )

    assert r["avg_daily_blocks_per_path"] > 0

    day_limit = START * 0.02
    n_days = max(1, r["trades_in_sample"] // max(1, r["day_size"] or 1))
    floor = START - day_limit * (n_days + 1)
    assert r["final_equity_p5"] >= floor - 1e-6
    print("OK MC limite diario acota")


def test_puertas():
    bad = {
        "oos": {
            "profit_factor": 0.8,
            "expectancy_mxn": -2.0,
            "trades": 40,
            "max_drawdown_pct": 22.0
        },
        "stress_oos": {"expectancy_mxn": -3.0},
        "montecarlo": {"ok": True, "prob_ruin_pct": 35.0},
        "cost_stress": 2.0
    }
    g = reports.evaluate_gates(bad, {"validation": {}})
    assert g["passed"] is False
    assert sum(1 for _, ok in g["gates"] if ok) == 0

    good = {
        "oos": {
            "profit_factor": 1.6,
            "expectancy_mxn": 4.0,
            "trades": 150,
            "max_drawdown_pct": 6.0
        },
        "stress_oos": {"expectancy_mxn": 1.0},
        "montecarlo": {"ok": True, "prob_ruin_pct": 1.0},
        "cost_stress": 2.0
    }
    g2 = reports.evaluate_gates(good, {"validation": {}})
    assert g2["passed"] is True

    g3 = reports.evaluate_gates({**good, "montecarlo": {"ok": False}}, {"validation": {}})
    assert g3["passed"] is False
    print("OK puertas")


def test_reporte():
    cfg = {
        "mode": "mediano_plazo",
        "account": {
            "entity": "XM",
            "account_type": "Ultra Low Micro",
            "currency": "MXN",
            "starting_balance_mxn": START,
            "leverage": 100,
            "swap_free": True
        },
        "risk": {"risk_per_trade_pct": 1.0, "max_daily_loss_pct": 2.0},
        "costs": {"spread_pips_est": 0.8, "slippage_pips_est": 0.3, "swap_free": True},
        "market": {"tf_fast": "4h", "tf_slow": "1day", "pairs": ["USD/JPY", "EUR/GBP", "AUD/CAD"]},
        "strategy": {
            "ema_fast": 20, "ema_slow": 50, "rsi_period": 14, "atr_period": 14,
            "sl_atr_multiplier": 2.5, "tp_rr": 2.5, "swing_lookback": 20,
            "score_threshold": 70
        },
        "validation": {}
    }

    res = {
        "generated_utc": "2026-01-01T00:00:00+00:00",
        "usdmxn": 19.85,
        "fx_live": False,
        "coverage": [{
            "pair": "EUR/USD",
            "tf_fast": "4h",
            "bars_fast": 1000,
            "tf_slow": "1day",
            "bars_slow": 250,
            "from": "2025-01-01",
            "to": "2025-06-01"
        }],
        "coverage_warning": None,
        "cost_stress": 2.0,
        "test_frac": 0.3,
        "per_pair": [],
        "in_sample": metrics_from_trades(synth(70), START),
        "oos": metrics_from_trades(synth(30), START),
        "oos_windows": split_windows(synth(100), START)["windows"],
        "stress_oos": metrics_from_trades(synth(30, seed=2), START),
        "montecarlo": run_montecarlo(synth(150), START, n_paths=80, seed=1)
    }

    res["gates"] = reports.evaluate_gates(res, cfg)
    md = reports.build_markdown(res, cfg)

    for token in ("# Reporte Etapa 5", "Walk-forward", "Monte Carlo", "Puertas", "Veredicto", "TF rapida", "Pares:"):
        assert token in md

    print("OK reporte (" + str(len(md.splitlines())) + " lineas)")


def test_decide_dynamic_timeframes():
    cfg = {
        "strategy": {
            "tp_rr": 2.5,
            "sl_atr_multiplier": 2.5,
            "score_threshold": 70
        },
        "risk": {
            "min_reward_risk": 1.5
        }
    }

    feats = {
        "fast_label": "4h",
        "slow_label": "1day",
        "trend_fast": "ALCISTA",
        "trend_slow": "ALCISTA",
        "close": 1.1000,
        "ema20": 1.0990,
        "rsi": 50.0,
        "atr": 0.0010,
        "swing_low": 1.0980,
        "swing_high": 1.1020
    }

    sig = decide("EUR/USD", feats, cfg)
    assert sig["direction"] in {"BUY", "WAIT"}
    assert sig["fast_label"] == "4h"
    assert sig["slow_label"] == "1day"
    assert any("4h" in r and "1day" in r for r in sig["reasons"])
    print("OK decide usa tf_fast/tf_slow dinamicos")


def test_pip_value_crosses_micro():
    # Verifica que NO se infle a ~120 MXN/pip y que cruces sin USD calculen MXN.
    # contract_size = 1000 y lot = 0.01 => 10 unidades.
    keys = [
        "contract_size", "usdjpy_fallback", "gbpusd_fallback",
        "audusd_fallback", "usdcad_fallback", "usdchf_fallback", "nzdusd_fallback"
    ]
    old = {k: risk.CFG["account"].get(k, "__missing__") for k in keys}
    try:
        risk.CFG["account"].update({
            "contract_size": 1000,
            "usdjpy_fallback": 150.0,
            "gbpusd_fallback": 1.27,
            "audusd_fallback": 0.65,
            "usdcad_fallback": 1.38,
            "usdchf_fallback": 0.88,
            "nzdusd_fallback": 0.60
        })

        v_usdjpy_10u, _ = risk.pip_value_mxn("USD/JPY", 0.01, 150.0, 19.85)
        v_eurjpy_10u, _ = risk.pip_value_mxn("EUR/JPY", 0.01, 160.0, 19.85)
        v_eurgbp_10u, exact_eurgbp = risk.pip_value_mxn("EUR/GBP", 0.01, 0.85, 19.85)
        v_audcad_10u, exact_audcad = risk.pip_value_mxn("AUD/CAD", 0.01, 0.90, 19.85)

        # Nunca debe estar en escala de ~120 MXN/pip.
        assert v_usdjpy_10u < 1.0
        assert v_eurjpy_10u < 1.0
        assert v_eurgbp_10u < 1.0
        assert v_audcad_10u < 1.0

        # Escala micro realista para 10 unidades.
        assert 0.005 < v_usdjpy_10u < 0.05
        assert 0.005 < v_eurjpy_10u < 0.05
        assert 0.015 < v_eurgbp_10u < 0.035
        assert 0.008 < v_audcad_10u < 0.025

        # Cruces sin USD con fallback deben marcarse no exactos.
        assert exact_eurgbp is False
        assert exact_audcad is False

        # Referencia ~0.12-0.25 MXN/pip para 100 unidades (lot=0.1 con contract=1000).
        v_usdjpy_100u, _ = risk.pip_value_mxn("USD/JPY", 0.1, 150.0, 19.85)
        v_eurjpy_100u, _ = risk.pip_value_mxn("EUR/JPY", 0.1, 160.0, 19.85)
        v_eurgbp_100u, _ = risk.pip_value_mxn("EUR/GBP", 0.1, 0.85, 19.85)
        v_audcad_100u, _ = risk.pip_value_mxn("AUD/CAD", 0.1, 0.90, 19.85)

        assert 0.08 < v_usdjpy_100u < 0.18
        assert 0.08 < v_eurjpy_100u < 0.18
        assert 0.20 < v_eurgbp_100u < 0.30
        assert 0.10 < v_audcad_100u < 0.20

        # Notional sanity para margen.
        n_eurgbp = risk.notional_usd("EUR/GBP", 0.01, 0.85)
        n_audcad = risk.notional_usd("AUD/CAD", 0.01, 0.90)
        assert 5.0 < n_eurgbp < 20.0
        assert 3.0 < n_audcad < 15.0

        print(
            "OK pip cruces micro: 10u USDJPY=" + format(v_usdjpy_10u, ".4f")
            + " EURJPY=" + format(v_eurjpy_10u, ".4f")
            + " EURGBP=" + format(v_eurgbp_10u, ".4f")
            + " AUDCAD=" + format(v_audcad_10u, ".4f")
            + " | 100u EURGBP=" + format(v_eurgbp_100u, ".4f")
            + " AUDCAD=" + format(v_audcad_100u, ".4f")
        )
    finally:
        for k, v in old.items():
            if v == "__missing__":
                risk.CFG["account"].pop(k, None)
            else:
                risk.CFG["account"][k] = v


def _lookahead_frames():
    n_days = 300
    daily_dt = pd.date_range("2024-01-01", periods=n_days, freq="D", tz="UTC")
    rng = np.random.default_rng(7)
    close = (
        1.10
        + 0.03 * np.sin(np.arange(n_days) * 0.16)
        + 0.0008 * np.arange(n_days)
        + rng.normal(0, 0.0003, n_days)
    )
    prev = np.r_[close[0], close[:-1]]
    daily = pd.DataFrame({
        "datetime": daily_dt,
        "open": prev,
        "high": np.maximum(close, prev) + 0.002,
        "low": np.minimum(close, prev) - 0.002,
        "close": close,
    })

    fast_dt = pd.date_range(
        daily_dt[80], daily_dt[-1] + pd.Timedelta(days=1), freq="4h", tz="UTC"
    )
    by_date = {d.date(): c for d, c in zip(daily_dt, close)}
    fast_close = np.array([by_date.get(ts.date(), np.nan) for ts in fast_dt])
    prev_f = np.r_[fast_close[0], fast_close[:-1]]
    fast = pd.DataFrame({
        "datetime": fast_dt,
        "open": prev_f,
        "high": np.maximum(fast_close, prev_f) + 0.001,
        "low": np.minimum(fast_close, prev_f) - 0.001,
        "close": fast_close,
    })
    return daily, fast.dropna(subset=["close"]).reset_index(drop=True)


def test_no_lookahead_slow_candle():
    from xm_forex.backtest import build_features, _trend_series

    daily, fast = _lookahead_frames()
    trend = _trend_series(daily, 20, 50, 0)

    k = None
    for i in range(90, len(daily) - 1):
        a, b = str(trend.iloc[i]), str(trend.iloc[i + 1])
        if a != b and a != "INDEFINIDO" and b != "INDEFINIDO":
            k = i
            break

    assert k is not None, "fixture sin cambio de tendencia lenta"

    day_d = daily["datetime"].iloc[k + 1]
    cfg = {
        "market": {"tf_fast": "4h", "tf_slow": "1day"},
        "strategy": {
            "ema_fast": 20, "ema_slow": 50, "rsi_period": 14,
            "atr_period": 14, "swing_lookback": 20,
        },
    }
    m = build_features("EUR/USD", fast, daily, cfg, "4h", "1day")
    rows = m[m["datetime"].dt.date == day_d.date()]
    at12 = rows[rows["datetime"].dt.hour == 12]

    assert len(rows) > 0
    assert len(at12) == 1
    # A las 12:00 del dia D solo puede leer la tendencia de D-1.
    assert str(at12.iloc[0]["trend_slow"]) == str(trend.iloc[k])
    assert str(at12.iloc[0]["trend_slow"]) != str(trend.iloc[k + 1])
    assert set(rows["trend_slow"]) == {str(trend.iloc[k])}
    print("OK sin lookahead vela lenta: " + str(day_d.date())
          + " usa " + str(trend.iloc[k]) + " y no " + str(trend.iloc[k + 1]))


def _portfolio_cfg():
    return {
        "mode": "test",
        "account": {
            "starting_balance_mxn": START,
            "leverage": 100,
            "contract_size": 1000,
            "min_lot": 0.01,
            "lot_step": 0.01,
            "stop_out_level_pct": 20.0,
            "usd_mxn_fallback": 19.85,
            "usdjpy_fallback": 150.0,
            "gbpusd_fallback": 1.27,
            "audusd_fallback": 0.65,
            "usdcad_fallback": 1.38,
            "usdchf_fallback": 0.88,
            "nzdusd_fallback": 0.60,
        },
        "risk": {
            "risk_per_trade_pct": 1.0,
            "max_daily_loss_pct": 2.0,
            "max_open_positions": 3,
            "max_holding_hours": 336,
            "max_simultaneous_same_currency": 1,
        },
        "costs": {
            "spread_pips_est": 0.8,
            "slippage_pips_est": 0.3,
            "commission_per_lot": 0.0,
        },
        "market": {
            "pairs": ["EUR/USD", "EUR/GBP"],
            "tf_fast": "4h",
            "tf_slow": "1day",
        },
        "strategy": {
            "ema_fast": 20, "ema_slow": 50, "rsi_period": 14,
            "atr_period": 14, "sl_atr_multiplier": 2.5, "tp_rr": 2.5,
            "score_threshold": 70, "swing_lookback": 20,
        },
    }


def _portfolio_frames(price=1.10, days=60, start="2025-03-01"):
    daily_dt = pd.date_range("2025-01-01", periods=150, freq="D", tz="UTC")
    daily_close = price + 0.0015 * np.sin(np.arange(150) * 0.2)
    prev_d = np.r_[daily_close[0], daily_close[:-1]]
    daily = pd.DataFrame({
        "datetime": daily_dt,
        "open": prev_d,
        "high": np.maximum(daily_close, prev_d) + 0.002,
        "low": np.minimum(daily_close, prev_d) - 0.002,
        "close": daily_close,
    })

    fast_dt = pd.date_range(start, periods=days * 6, freq="4h", tz="UTC")
    fast_close = price + 0.0005 * np.sin(np.arange(len(fast_dt)) * 0.3)
    prev_f = np.r_[fast_close[0], fast_close[:-1]]
    fast = pd.DataFrame({
        "datetime": fast_dt,
        "open": prev_f,
        "high": np.maximum(fast_close, prev_f) + 0.02,
        "low": np.minimum(fast_close, prev_f) - 0.02,
        "close": fast_close,
    })
    return fast, daily


def _stub_decide(pair, feats, cfg):
    out = {
        "pair": pair, "direction": "WAIT", "score": 0,
        "reasons": [], "blocks": [],
        "entry": None, "sl": None, "tp1": None, "tp2": None, "rr": None,
        "fast_label": feats.get("fast_label"),
        "slow_label": feats.get("slow_label"),
    }
    if int(feats.get("n_bars_fast", 0)) == 100:
        c = float(feats["close"])
        out.update(
            direction="BUY", score=100, reasons=["stub"],
            entry=c, sl=c - 0.01, tp1=c + 0.01, tp2=c + 0.02, rr=1.5
        )
    return out


def _stub_decide_many(pair, feats, cfg):
    out = _stub_decide(pair, feats, cfg)
    if int(feats.get("n_bars_fast", 0)) >= 100:
        c = float(feats["close"])
        out.update(
            direction="BUY", score=100, reasons=["stub-many"],
            entry=c, sl=c - 0.01, tp1=c + 0.01, tp2=c + 0.02, rr=1.5
        )
    return out


def test_portfolio_shared_account():
    import xm_forex.backtest as bt

    frames = {
        "EUR/USD": _portfolio_frames(1.10),
        "EUR/GBP": _portfolio_frames(0.85),
    }
    cfg = _portfolio_cfg()
    old = bt.decide
    bt.decide = _stub_decide
    try:
        res = bt.run_portfolio_backtest(
            ["EUR/USD", "EUR/GBP"], frames, 19.85, cfg,
            fast_interval="4h", slow_interval="1day"
        )
    finally:
        bt.decide = old

    t = res["trades"]
    assert len(t) == 1, "solo debe abrir una posicion por moneda compartida"
    assert t.iloc[0]["pair"] == "EUR/USD"
    assert res["stats"]["blocked_currency"] >= 1
    assert len(res["per_pair"]) == 2
    assert res["metrics"]["trades"] == 1
    print("OK cartera compartida: 1 trade, EUR/GBP bloqueado por exposicion a EUR")


def test_portfolio_commission():
    import copy
    import xm_forex.backtest as bt

    frames = {"EUR/USD": _portfolio_frames(1.10)}
    c0 = _portfolio_cfg()
    c1 = copy.deepcopy(c0)
    c1["costs"]["commission_per_lot"] = 10.0

    old = bt.decide
    bt.decide = _stub_decide
    try:
        r0 = bt.run_portfolio_backtest(["EUR/USD"], frames, 19.85, c0)
        r1 = bt.run_portfolio_backtest(["EUR/USD"], frames, 19.85, c1)
    finally:
        bt.decide = old

    assert len(r0["trades"]) == 1 and len(r1["trades"]) == 1
    lot = float(r0["trades"].iloc[0]["lot"])
    diff = float(r1["trades"].iloc[0]["pnl_mxn"]) - float(r0["trades"].iloc[0]["pnl_mxn"])
    assert abs(diff + 10.0 * lot) < 1e-6
    print("OK comision por lote aplicada: " + format(diff, ".4f") + " MXN")


def test_portfolio_daily_block():
    import xm_forex.backtest as bt

    frames = {"EUR/USD": _portfolio_frames(1.10)}
    cfg = _portfolio_cfg()
    old = bt.decide
    bt.decide = _stub_decide_many
    try:
        res = bt.run_portfolio_backtest(["EUR/USD"], frames, 19.85, cfg)
    finally:
        bt.decide = old

    assert res["stats"]["blocked_daily"] > 0
    assert res["stats"]["exits_sl"] > 0
    print("OK bloqueo diario global activado " + str(res["stats"]["blocked_daily"]) + " veces")


if __name__ == "__main__":
    test_detect()
    test_extremos()
    test_wf_cronologico()
    test_mc_insuficiente()
    test_mc_reproducible()
    test_mc_limite_diario()
    test_puertas()
    test_reporte()
    test_decide_dynamic_timeframes()
    test_pip_value_crosses_micro()
    test_no_lookahead_slow_candle()
    test_portfolio_shared_account()
    test_portfolio_commission()
    test_portfolio_daily_block()
    print("")
    print("TODAS LAS PRUEBAS PASARON (datos sinteticos)")

