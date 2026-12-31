import math
from collections import Counter
from datetime import datetime
import numpy as np
import pandas as pd
import MetaTrader5 as mt5

ACTIVOS_INFO = ["GOLD#", "BTCUSD#", "ETHUSD#", "US100Cash#", "US500Cash#", "US30Cash#", "OILCash#", "USDJPY#", "EURUSD#"]

def calcular_lempel_ziv(bin_seq: np.ndarray) -> float:
    """Entropia de Lempel-Ziv de Kontoyiannis (AFML Cap. 18, Snippet 18.1)."""
    s = "".join(str(int(x)) for x in bin_seq)
    n = len(s)
    if n < 20:
        return 1.0
    l_sum = 0.0
    count = 0
    for i in range(1, n // 2):
        l = 1
        while i + l <= n and s[i : i + l] in s[:i]:
            l += 1
        l_sum += l / max(np.log2(i + 1), 1.0)
        count += 1
    if l_sum <= 1e-9 or count == 0:
        return 1.0
    return float(np.clip(count / l_sum, 0.0, 1.30))

def calcular_informacion_mutua(x: np.ndarray, y: np.ndarray, q_bins: int = 10) -> float:
    """Informacion Mutua empirica I(X;Y) por cuantiles (robusta a colas pesadas)."""
    bx = np.unique(np.quantile(x, np.linspace(0, 1, q_bins + 1)))
    by = np.unique(np.quantile(y, np.linspace(0, 1, q_bins + 1)))
    if len(bx) < 3 or len(by) < 3:
        return 0.0
    c_xy = np.histogram2d(x, y, bins=[bx, by])[0]
    p_xy = c_xy / max(float(np.sum(c_xy)), 1.0)
    p_x = np.sum(p_xy, axis=1, keepdims=True)
    p_y = np.sum(p_xy, axis=0, keepdims=True)
    p_x_p_y = p_x @ p_y
    mask = (p_xy > 0) & (p_x_p_y > 0)
    return float(np.sum(p_xy[mask] * np.log(p_xy[mask] / p_x_p_y[mask])))

def permutation_entropy(ts: np.ndarray, order: int = 4, delay: int = 1) -> float:
    n = len(ts)
    if n < order * delay + 10:
        return 1.0
    perms = [
        tuple(np.argsort(ts[i : i + order * delay : delay]))
        for i in range(n - (order - 1) * delay)
    ]
    counts = Counter(perms)
    total = float(len(perms))
    probs = np.array([c / total for c in counts.values()], dtype=float)
    pe = -float(np.sum(probs * np.log2(probs)))
    pe_max = math.log2(math.factorial(order))
    return float(np.clip(pe / pe_max, 0.0, 1.0))

def metrologia_entropia() -> tuple[bool, dict]:
    rng = np.random.default_rng(2026)
    pe_rw = permutation_entropy(rng.normal(0.0, 1.0, size=1000), order=4, delay=1)
    serie_ord = np.sin(np.linspace(0, 20 * np.pi, 1000)) + 0.05 * rng.normal(0, 1, 1000)
    pe_st = permutation_entropy(serie_ord, order=4, delay=1)
    ok = (pe_rw > 0.98) and (pe_st < 0.92)
    return ok, {"rw_entropy": round(pe_rw, 4), "ordered_entropy": round(pe_st, 4)}

def main() -> None:
    ok, cal = metrologia_entropia()
    if not ok:
        print(f"[FALLO METROLOGIA RAM] {cal}")
        return

    if not mt5.initialize():
        print("[ERROR] Abre MetaTrader 5 antes de ejecutar entropia_shannon.")
        return

    resultados = []
    for s in ACTIVOS_INFO:
        if mt5.symbol_info(s):
            mt5.symbol_select(s, True)
            r = mt5.copy_rates_from_pos(s, mt5.TIMEFRAME_M15, 0, 220)
            if r is not None and len(r) >= 200:
                cl = pd.DataFrame(r[:-1])["close"].astype(float).values[-200:]
                pe_val = permutation_entropy(cl, order=4, delay=1)
                resultados.append((pe_val, s))

    mt5.shutdown()
    resultados.sort()

    print("=" * 98)
    print(f" QUANT LAB — ENTROPIA DE PERMUTACION & TEORIA DE LA INFORMACION (M15) | {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f" Metrologia RAM: PASS (Ruido={cal['rw_entropy']} vs Orden={cal['ordered_entropy']}) | Muestra: 200 velas M15")
    print("=" * 98)
    print(f" {'ACTIVO':<11} | {'ENTROPIA (0-1)':<14} | {'NIVEL DE AZAR':<14} | {'DIAGNOSTICO INFORMACIONAL'}")
    print("-" * 98)
    for pe_val, s in resultados:
        if pe_val < 0.955:
            diag = "ALTA ESTRUCTURA (Flujo algoritmico ordenado)"
        elif pe_val < 0.980:
            diag = "ESTRUCTURA MODERADA (Apto con filtro macro)"
        else:
            diag = "RUIDO TERMICO PURO (Eficiencia maxima -> No operar)"
        print(f" {s:<11} | {pe_val:^14.4f} | {pe_val*100:6.1f}% azar  | {diag}")
    print("=" * 98)

if __name__ == "__main__":
    main()
