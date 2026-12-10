import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# 1. Normalizar escala de Kalman y ventana de Ornstein-Uhlenbeck en indicators.py
p_ind = ROOT / "xm_forex" / "indicators.py"
code = p_ind.read_text(encoding="utf-8")

old_k = '''def kalman_filter(close, q=1e-5, r=1e-3):
    y = close.to_numpy(dtype=float)
    n = len(y)
    pos = np.zeros(n, dtype=float)
    vel = np.zeros(n, dtype=float)
    if n == 0:
        return pd.Series(pos, index=close.index), pd.Series(vel, index=close.index)
    x = np.array([y[0], 0.0], dtype=float)
    P = np.eye(2, dtype=float)
    F = np.array([[1.0, 1.0], [0.0, 1.0]], dtype=float)
    H = np.array([[1.0, 0.0]], dtype=float)
    Q = np.array([[q, 0.0], [0.0, q]], dtype=float)
    R = np.array([[r]], dtype=float)'''

new_k = '''def kalman_filter(close, q_rel=2e-4, r_rel=2e-3):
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
    R = np.array([[r]], dtype=float)'''

code = code.replace(old_k, new_k).replace("def ou_halflife(close, window=60):", "def ou_halflife(close, window=90):")
p_ind.write_text(code, encoding="utf-8")

# 2. Ajustar max_ou_halflife a 60.0 en config.json
p_cfg = ROOT / "config.json"
cfg = json.loads(p_cfg.read_text(encoding="utf-8"))
cfg["strategy"]["max_ou_halflife"] = 60.0
p_cfg.write_text(json.dumps(cfg, indent=2), encoding="utf-8")
print("OK Escala de Kalman normalizada por precio + OU ajustado.")
