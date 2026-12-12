import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent

p_cfg = ROOT / "config.json"
cfg = json.loads(p_cfg.read_text(encoding="utf-8"))
cfg["risk"]["breakeven_trigger_rr"] = 1.0
cfg["risk"]["max_simultaneous_same_currency"] = 2
cfg["market"]["pairs"] = ["EUR/USD", "GBP/USD", "USD/JPY", "USD/CAD", "AUD/USD"]
cfg["strategy"]["adx_period"] = 14
cfg["strategy"]["min_adx"] = 22.0
cfg["profiles"]["mediano_plazo"]["strategy"]["tp_rr"] = 2.0
cfg["profiles"]["mediano_plazo"]["strategy"]["sl_atr_multiplier"] = 2.2
cfg["profiles"]["mediano_plazo"]["risk"]["max_holding_hours"] = 504
p_cfg.write_text(json.dumps(cfg, indent=2), encoding="utf-8")

p_ind = ROOT / "xm_forex" / "indicators.py"
ind_code = p_ind.read_text(encoding="utf-8")
if "def adx(" not in ind_code:
    ind_code += '''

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
'''
    p_ind.write_text(ind_code, encoding="utf-8")

p_dec = ROOT / "xm_forex" / "decide.py"
dec_code = p_dec.read_text(encoding="utf-8")
if "min_adx" not in dec_code:
    old_block = '''    if direction is None:
        out["score"] = score
        out["reasons"] = reasons
        return out'''
    new_block = '''    if direction is None:
        out["score"] = score
        out["reasons"] = reasons
        return out

    adx_val = float(feats.get("adx", 25.0))
    min_adx = float(s.get("min_adx", 22.0))
    out["adx"] = adx_val
    if adx_val < min_adx:
        out["blocks"].append("mercado lateral (ADX " + format(adx_val, ".1f") + " < " + format(min_adx, ".1f") + ")")
        out["score"] = score
        out["reasons"] = reasons
        return out'''
    p_dec.write_text(dec_code.replace(old_block, new_block), encoding="utf-8")

p_str = ROOT / "xm_forex" / "strategy.py"
str_code = p_str.read_text(encoding="utf-8")
if '"adx":' not in str_code:
    str_code = str_code.replace(
        '"atr": float(ind.atr(df_fast, int(s["atr_period"])).iloc[-1]),',
        '"atr": float(ind.atr(df_fast, int(s["atr_period"])).iloc[-1]),\n        "adx": float(ind.adx(df_fast, int(s.get("adx_period", 14))).iloc[-1]),'
    )
    p_str.write_text(str_code, encoding="utf-8")

p_bt = ROOT / "xm_forex" / "backtest.py"
bt_code = p_bt.read_text(encoding="utf-8")
if '"adx":' not in bt_code:
    bt_code = bt_code.replace(
        'm["atr"] = ind.atr(m, atr_p)',
        'm["atr"] = ind.atr(m, atr_p)\n    m["adx"] = ind.adx(m, int(s.get("adx_period", 14)))'
    )
    bt_code = bt_code.replace(
        '"atr": float(atr),',
        '"atr": float(atr),\n            "adx": float(row["adx"]) if not pd.isna(row["adx"]) else 25.0,'
    )
    bt_code = bt_code.replace(
        '"atr": float(row["atr"]),',
        '"atr": float(row["atr"]),\n                "adx": float(row["adx"]) if not pd.isna(row["adx"]) else 25.0,'
    )
if "breakeven_trigger_rr" not in bt_code:
    old_exit = '''    def bar_exit(pos, bar, allow_time=False):
        # SL primero: si SL y TP caen en la misma vela, se asume SL.
        hi = float(bar["high"])
        lo = float(bar["low"])'''
    new_exit = '''    be_rr = float(rk.get("breakeven_trigger_rr", 1.0))

    def bar_exit(pos, bar, allow_time=False):
        # SL primero: si SL y TP caen en la misma vela, se asume SL.
        hi = float(bar["high"])
        lo = float(bar["low"])
        init_risk = pos.setdefault("init_risk", abs(pos["entry"] - pos["sl"]))
        if be_rr > 0 and init_risk > 0:
            if pos["direction"] == "BUY" and hi >= pos["entry"] + be_rr * init_risk:
                pos["sl"] = max(pos["sl"], pos["entry"])
            elif pos["direction"] == "SELL" and lo <= pos["entry"] - be_rr * init_risk:
                pos["sl"] = min(pos["sl"], pos["entry"])'''
    bt_code = bt_code.replace(old_exit, new_exit)
    p_bt.write_text(bt_code, encoding="utf-8")

print("ACTUALIZACION v6.1 COMPLETADA CON EXITO.")
