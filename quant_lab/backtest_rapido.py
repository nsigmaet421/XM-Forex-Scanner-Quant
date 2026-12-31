from datetime import datetime
import numpy as np
import pandas as pd
import MetaTrader5 as mt5

ACTIVOS_TEST = ["USDJPY#", "EURJPY#", "GBPJPY#", "CHFJPY#", "CADJPY#", "GOLD#", "BTCUSD#", "ETHUSD#", "EURUSD#", "AUDUSD#"]

def resolver_simbolo(sym_pref: str) -> str | None:
    for s in (sym_pref, sym_pref.replace("#", ""), sym_pref.upper()):
        if mt5.symbol_info(s) is not None:
            mt5.symbol_select(s, True)
            return s
    return None

def calcular_hurst_dfa(ts: np.ndarray) -> float:
    n = len(ts)
    if n < 80:
        return 0.50
    y = np.cumsum(ts - np.mean(ts))
    scales = np.array([8, 12, 18, 26, 38, 50])
    scales = scales[scales <= n // 4]
    flucts, valid_s = [], []
    for s in scales:
        n_segs = n // s
        if n_segs < 2:
            continue
        x = np.arange(s)
        rms = [np.sqrt(np.mean((y[v*s:(v+1)*s] - np.polyval(np.polyfit(x, y[v*s:(v+1)*s], 1), x))**2)) for v in range(n_segs)]
        m = np.mean(rms)
        if m > 1e-12:
            flucts.append(m)
            valid_s.append(s)
    if len(valid_s) < 3:
        return 0.50
    return float(np.clip(np.polyfit(np.log(valid_s), np.log(flucts), 1)[0], 0.05, 0.95))

def simular_activo_hibrido(df: pd.DataFrame, spread_px: float) -> dict:
    """Simula entrada con Orden Limite (0.35 ATR retroceso, exp 4h) + Parcial 60% TP1 (+1R) + BE."""
    cl = df["close"].astype(float).values
    hi = df["high"].astype(float).values
    lo = df["low"].astype(float).values
    vol = df["tick_volume"].astype(float).values

    r = np.log(cl[1:] / cl[:-1])
    tr = np.maximum(hi[1:] - lo[1:], np.maximum(np.abs(hi[1:] - cl[:-1]), np.abs(lo[1:] - cl[:-1])))
    atr = pd.Series(tr).rolling(14).mean().values
    ema20 = pd.Series(cl).ewm(span=20, adjust=False).mean().values
    ema50 = pd.Series(cl).ewm(span=50, adjust=False).mean().values

    trades_r = []
    i = 220
    n = len(cl) - 42

    while i < n:
        h_exp = calcular_hurst_dfa(r[i-200:i])
        rvol = vol[i] / max(np.mean(vol[i-48:i]), 1.0)

        log_hl = np.log(hi[i-23:i+1] / np.maximum(lo[i-23:i+1], 1e-12))
        var_p = np.mean(log_hl ** 2) / (4.0 * np.log(2.0))
        var_c = np.var(r[i-24:i], ddof=1)
        vr_park = np.sqrt(var_p / max(var_c, 1e-14))

        atr_act = atr[i - 1]
        if np.isnan(atr_act) or atr_act <= 0 or (spread_px / atr_act) > 0.15:
            i += 1
            continue

        sig = 0
        if h_exp > 0.56 and rvol >= 1.0:
            if ema20[i] > ema50[i] and cl[i] > ema20[i]:
                sig = 1
            elif ema20[i] < ema50[i] and cl[i] < ema20[i]:
                sig = -1

        if sig == 0:
            i += 1
            continue

        # 1. Colocar Orden Limite esperando retroceso de 0.35 ATR (maximo 4 horas)
        p_limit = cl[i] - sig * (0.35 * atr_act)
        idx_fill = -1
        for w in range(1, 5):
            if sig == 1 and lo[i + w] <= p_limit:
                idx_fill = i + w
                break
            elif sig == -1 and hi[i + w] >= p_limit:
                idx_fill = i + w
                break

        if idx_fill == -1:
            # No retrocedio en 4h -> Orden expira sin costo
            i += 2
            continue

        # 2. Gestion de Posicion Abierta: SL dinamico, TP1 (+1.0R -> 60% + BE), TP2 (+2.0R -> 40%)
        mult_sl = 1.5 if vr_park > 1.25 else 1.2
        sl_d = mult_sl * atr_act
        costo_r = spread_px / sl_d

        sl_px = p_limit - sig * sl_d
        tp1_px = p_limit + sig * (1.0 * sl_d)
        tp2_px = p_limit + sig * (2.0 * sl_d)

        tp1_tocado = False
        pnl_r = 0.0
        salto = 1

        for k in range(1, 36):
            salto = k
            if sig == 1:
                if lo[idx_fill + k] <= sl_px:
                    pnl_r = (0.60 * 1.0 + 0.40 * 0.0 - costo_r) if tp1_tocado else (-1.0 - costo_r)
                    break
                if not tp1_tocado and hi[idx_fill + k] >= tp1_px:
                    tp1_tocado = True
                    sl_px = p_limit  # Mover SL a Breakeven
                if hi[idx_fill + k] >= tp2_px:
                    pnl_r = (0.60 * 1.0 + 0.40 * 2.0) - costo_r  # +1.40R neto
                    break
            else:
                if hi[idx_fill + k] >= sl_px:
                    pnl_r = (0.60 * 1.0 + 0.40 * 0.0 - costo_r) if tp1_tocado else (-1.0 - costo_r)
                    break
                if not tp1_tocado and lo[idx_fill + k] <= tp1_px:
                    tp1_tocado = True
                    sl_px = p_limit
                if lo[idx_fill + k] <= tp2_px:
                    pnl_r = (0.60 * 1.0 + 0.40 * 2.0) - costo_r
                    break
        else:
            rem_r = ((cl[idx_fill + 35] - p_limit) * sig) / sl_d
            pnl_r = (0.60 * 1.0 + 0.40 * rem_r - costo_r) if tp1_tocado else (rem_r - costo_r)

        trades_r.append(pnl_r)
        i = idx_fill + salto

    if not trades_r:
        return {"trades": 0, "wr": 0.0, "pf": 0.0, "ev": 0.0, "net_r": 0.0}

    arr = np.array(trades_r)
    wins = arr[arr > 0]
    losses = arr[arr < 0]
    gp = float(np.sum(wins)) if len(wins) > 0 else 0.0
    gl = abs(float(np.sum(losses))) if len(losses) > 0 else 0.0
    return {
        "trades": len(arr),
        "wr": round(float(np.mean(arr > 0)) * 100.0, 1),
        "pf": round(gp / gl, 2) if gl > 0 else 99.9,
        "ev": round(float(np.mean(arr)), 3),
        "net_r": round(float(np.sum(arr)), 2),
    }

def main() -> None:
    if not mt5.initialize():
        print("[ERROR] Abre MetaTrader 5 antes de ejecutar el backtester.")
        return

    ahora_pue = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print("=" * 116)
    print(f" QUANT LAB — WALK-FORWARD HIBRIDO (2,600 Velas H1 ~ 5 Meses) | {ahora_pue} Puebla")
    print(f" Reglas: Hurst>0.56 + RVOL>=1.0x | Orden Limite (-0.35 ATR, Exp 4h) + Parcial 60% TP1 (+1R) + Breakeven")
    print("=" * 116)
    print(f" {'ACTIVO':<8} | {'TRADES':<6} | {'WIN RATE':<9} | {'PROFIT FACTOR':<13} | {'ESPERANZA (EV)':<15} | {'NETO (R)':<9} | {'VEREDICTO HIBRIDO'}")
    print("-" * 116)

    for a_pref in ACTIVOS_TEST:
        sym = resolver_simbolo(a_pref)
        if not sym:
            continue
        rh1 = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_H1, 0, 2600)
        tk = mt5.symbol_info_tick(sym)
        if rh1 is None or len(rh1) < 500 or not tk:
            continue

        df = pd.DataFrame(rh1[:-1])
        spread_px = float(tk.ask - tk.bid)
        m = simular_activo_hibrido(df, spread_px)

        if m["trades"] < 5:
            veredicto = "MUESTRA INSUFICIENTE (<5 trades)"
        elif m["pf"] >= 1.35 and m["ev"] > 0.12:
            veredicto = ">>> APTO PRODUCCION (Ventaja Real) <<<"
        elif m["pf"] >= 1.05:
            veredicto = "MARGINAL (Requiere filtro macro)"
        else:
            veredicto = "DESCARTADO (Esperanza negativa)"

        print(
            f" {sym:<8} | {m['trades']:^6} | {m['wr']:6.1f}%   | {m['pf']:^13.2f} | "
            f"{m['ev']:+9.3f} R     | {m['net_r']:+7.2f}R  | {veredicto}"
        )

    print("=" * 116)
    mt5.shutdown()

if __name__ == "__main__":
    main()
