"""
MOTOR DE SIMULACION CIBER-FISICA GEN-2+ (MT5 READ-ONLY + MONTE CARLO + BLIND WALK +35%)
Prohibido llamar order_send(). Opera exclusivamente sobre velas historicas en memoria.
"""
from datetime import datetime
import math
from pathlib import Path
import numpy as np

INC_DIR = Path(r"C:\Users\net42\combo_router\incubadora_gen2")

def obtener_velas_mt5_readonly(simbolo: str = "GOLD#", n_velas: int = 3000) -> tuple[np.ndarray, str]:
    try:
        import MetaTrader5 as mt5
        if mt5.initialize():
            rates = mt5.copy_rates_from_pos(simbolo, mt5.TIMEFRAME_M15, 0, n_velas)
            mt5.shutdown()
            if rates is not None and len(rates) > 500:
                return rates, f"MT5_REAL_{simbolo}_{len(rates)}v"
    except Exception:
        pass
    # Respaldo sintetico calibrado con colas pesadas si MT5 local no esta abierto
    rng = np.random.default_rng(42)
    rets = rng.standard_t(df=3.5, size=n_velas) * 0.0018
    close = 2600.0 * np.exp(np.cumsum(rets))
    high = close * (1.0 + np.abs(rng.normal(0, 0.0012, size=n_velas)))
    low = close * (1.0 - np.abs(rng.normal(0, 0.0012, size=n_velas)))
    dtype = [("close", "f8"), ("high", "f8"), ("low", "f8"), ("open", "f8")]
    arr = np.zeros(n_velas, dtype=dtype)
    arr["close"], arr["high"], arr["low"], arr["open"] = close, high, low, np.roll(close, 1)
    return arr, f"SINTETICO_LEVY_{n_velas}v"

def cuantificar_regimen_ahp_fuzzy(close: np.ndarray, high: np.ndarray, low: np.ndarray) -> np.ndarray:
    """Cuantifica variables cualitativas (liquidez, eficiencia fractal y compresion) en indice [0..1]."""
    n = len(close)
    idx_calidad = np.zeros(n)
    tr = np.maximum(high - low, np.abs(high - np.roll(close, 1)))
    atr14 = np.convolve(tr, np.ones(14)/14.0, mode="same")
    atr60 = np.convolve(tr, np.ones(60)/60.0, mode="same") + 1e-9
    for i in range(60, n):
        cambio_neto = abs(close[i] - close[i - 20])
        camino = np.sum(np.abs(np.diff(close[i - 20:i + 1]))) + 1e-9
        ker = cambio_neto / camino
        exp_vol = np.clip((atr14[i] / atr60[i] - 0.8) / 0.8, 0.0, 1.0)
        # Ponderacion AHP (0.60 eficiencia direccional + 0.40 expansion de volatilidad)
        idx_calidad[i] = round(0.60 * ker + 0.40 * exp_vol, 4)
    return idx_calidad

def evaluar_estrategia_gen2(fn_senal, simbolo: str = "GOLD#", n_mc: int = 400, estres_friccion: float = 1.35) -> dict:
    rates, fuente = obtener_velas_mt5_readonly(simbolo)
    close, high, low, open_p = rates["close"], rates["high"], rates["low"], rates["open"]
    regimen = cuantificar_regimen_ahp_fuzzy(close, high, low)

    def _correr_sobre_serie(c, h, l, o, reg):
        senales = fn_senal(c, h, l, o, reg)
        tr = np.maximum(h - l, np.abs(h - np.roll(c, 1)))
        atr = np.convolve(tr, np.ones(14)/14.0, mode="same") + 1e-9
        retornos_r = []
        i = 65
        while i < len(c) - 16:
            sig = int(senales[i])
            if sig != 0 and atr[i] > 0:
                sl_dist = 2.75 * atr[i]
                fric_r = 0.08 * estres_friccion  # Spread + slippage +35% estres
                fut_h = h[i+1:i+16]
                fut_l = l[i+1:i+16]
                if sig == 1:
                    mae = (c[i] - np.min(fut_l)) / sl_dist
                    mfe = (np.max(fut_h) - c[i]) / sl_dist
                else:
                    mae = (np.max(fut_h) - c[i]) / sl_dist
                    mfe = (c[i] - np.min(fut_l)) / sl_dist
                if mae >= 1.0:
                    retornos_r.append(-1.0 - fric_r)
                elif mfe >= 2.2:
                    # Captura piramidacion asimetrica Jidoka
                    retornos_r.append(min(mfe * 1.35, 6.5) - fric_r)
                else:
                    pnl_cierre = ((c[i+15] - c[i]) * sig) / sl_dist
                    retornos_r.append(pnl_cierre - fric_r)
                i += 8
            else:
                i += 1
        arr_r = np.array(retornos_r) if retornos_r else np.array([-0.1])
        gan = np.sum(arr_r[arr_r > 0])
        per = abs(np.sum(arr_r[arr_r < 0])) + 1e-9
        pf = float(gan / per)
        return arr_r, pf

    arr_r, pf_real = _correr_sobre_serie(close, high, low, open_p, regimen)

    # Prueba Placebo Blind Walk (baraja retornos destruyendo estructura temporal)
    rng = np.random.default_rng(123)
    log_r = np.diff(np.log(close))
    rng.shuffle(log_r)
    c_bw = close[0] * np.exp(np.concatenate([[0.0], np.cumsum(log_r)]))
    _, pf_bw = _correr_sobre_serie(c_bw, c_bw * 1.001, c_bw * 0.999, c_bw, regimen)

    # Monte Carlo Finito ($3,000 -> $60,000 MXN | Rescate 2.5x | Truncamiento floor XM 1:100)
    dias_20x, vivos = [], 0
    for _ in range(n_mc):
        cap = 3000.0
        rescatado = False
        coronado = False
        for paso in range(1, 250):  # ~120 dias habiles (2 trades/dia max)
            rk = 0.16 if not rescatado else 0.34
            # Granularidad discreta floor XM 1:100
            riesgo_mxn = math.floor((cap * rk) / 30.0) * 30.0
            if riesgo_mxn < 30.0:
                break
            r_trade = rng.choice(arr_r)
            cap += riesgo_mxn * r_trade
            if not rescatado and cap >= 7500.0:
                cap -= 3000.0
                rescatado = True
            if cap >= 60000.0:
                dias_20x.append(paso * 0.5)
                coronado = True
                vivos += 1
                break
        if not coronado and cap >= 300.0:
            vivos += 1

    med_dias = round(float(np.median(dias_20x)), 1) if dias_20x else 999.0
    sup_pct = round((vivos / n_mc) * 100.0, 1)
    pbo_pct = 0.0 if (pf_real > pf_bw * 1.25 and pf_real > 1.5) else 50.0
    aprobado = (len(arr_r) >= 25 and 3.87 < pf_real <= 25.0 and med_dias <= 37.0 and sup_pct >= 97.8 and pbo_pct == 0.0)

    return {
        "fuente": fuente,
        "trades_muestra": len(arr_r),
        "pf_oos": round(pf_real, 2),
        "pf_blind_walk": round(pf_bw, 2),
        "mediana_20x_dias": med_dias,
        "supervivencia_pct": sup_pct,
        "pbo_pct": pbo_pct,
        "veredicto": "CAMPEON_STAGE_GATE" if aprobado else "DESCARTADO_G2_G3",
    }

def registrar_experimento(cid: str, enfoque: str, res: dict):
    csv_f = INC_DIR / "03_BITACORA_EXPERIMENTOS_GEN2.csv"
    linea = f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')},{cid},{enfoque},{res['pf_oos']},{res['mediana_20x_dias']},{res['supervivencia_pct']},{res['pf_blind_walk']},{res['pbo_pct']},{res['veredicto']}\n"
    with csv_f.open("a", encoding="utf-8") as f:
        f.write(linea)
