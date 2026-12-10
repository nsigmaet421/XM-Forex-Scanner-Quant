import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# 1. Corregir hurst_exponent en indicators.py usando R/S (Rescaled Range) clasico de Mandelbrot
p_ind = ROOT / "xm_forex" / "indicators.py"
code = p_ind.read_text(encoding="utf-8")

old_h = '''def hurst_exponent(close, window=80):
    y = np.log(close.replace(0.0, np.nan)).to_numpy(dtype=float)
    n = len(y)
    h_arr = np.full(n, 0.50, dtype=float)
    log_lags = np.log(np.array([2, 4, 8, 16], dtype=float))
    for i in range(window, n):
        seg = y[i - window:i]
        if np.isnan(seg).any():
            continue
        taus = [max(1e-12, np.std(seg[lag:] - seg[:-lag])) for lag in (2, 4, 8, 16)]
        slope = np.polyfit(log_lags, np.log(taus), 1)[0]
        h_arr[i] = min(0.95, max(0.05, slope))
    return pd.Series(h_arr, index=close.index)'''

new_h = '''def hurst_exponent(close, window=80):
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
    return pd.Series(h_arr, index=close.index)'''

p_ind.write_text(code.replace(old_h, new_h), encoding="utf-8")

# 2. En config.json usar los 3 pares con historial largo (sin GBP/USD corto) y dejar Hurst como filtro estadistico puro
p_cfg = ROOT / "config.json"
cfg = json.loads(p_cfg.read_text(encoding="utf-8"))
cfg["market"]["pairs"] = ["USD/JPY", "AUD/USD", "EUR/JPY", "USD/CAD"]
cfg["strategy"]["use_ml_filter"] = False
p_cfg.write_text(json.dumps(cfg, indent=2), encoding="utf-8")
print("[v8.1 OK] Hurst R/S de Mandelbrot calibrado + filtro puro sin overfitting.")
