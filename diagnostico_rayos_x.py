import sys
from datetime import datetime, timezone
from pathlib import Path
import numpy as np
import pandas as pd
import MetaTrader5 as mt5

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from xm_forex.indicators import perm_entropy

ACTIVOS = ["USDJPY#", "EURJPY#", "GBPJPY#", "CADJPY#", "GOLD#", "BTCUSD#"]

def resolver_simbolo(sym_pref: str) -> str | None:
    for s in (sym_pref, sym_pref.replace("#", "")):
        if mt5.symbol_info(s) is not None:
            mt5.symbol_select(s, True)
            return s
    return None

def main() -> None:
    if not mt5.initialize():
        print("[ERROR] Abre MetaTrader 5 antes de ejecutar el diagnostico.")
        return

    acc = mt5.account_info()
    if not acc:
        print("[ERROR] No se pudo leer la informacion de cuenta.")
        mt5.shutdown()
        return

    ahora_pue = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ahora_utc = datetime.now(timezone.utc).strftime("%H:%M UTC")
    print("=" * 112)
    print(f" RADIOGRAFIA CUANTITATIVA XM | Cuenta #{acc.login} ({acc.currency}) | Balance: ${acc.balance:,.2f} | Palanca: 1:{acc.leverage}")
    print(f" Hora Local Puebla: {ahora_pue} | Hora Mercado: {ahora_utc}")
    print("=" * 112)

    retornos_h1 = {}
    filas = []

    for sym_pref in ACTIVOS:
        sym = resolver_simbolo(sym_pref)
        if not sym:
            continue

        rm15 = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M15, 0, 200)
        rh1 = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_H1, 0, 200)
        rh4 = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_H4, 0, 120)
        tk = mt5.symbol_info_tick(sym)
        info = mt5.symbol_info(sym)

        if rm15 is None or rh1 is None or rh4 is None or not tk or not info:
            continue

        df15 = pd.DataFrame(rm15[:-1])
        df1h = pd.DataFrame(rh1[:-1])
        df4h = pd.DataFrame(rh4[:-1])

        c15 = df15["close"].astype(float)
        c1h = df1h["close"].astype(float)
        c4h = df4h["close"].astype(float)

        r15 = np.log(c15 / c15.shift(1)).fillna(0.0)
        r1h = np.log(c1h / c1h.shift(1)).fillna(0.0)
        r4h = np.log(c4h / c4h.shift(1)).fillna(0.0)
        retornos_h1[sym] = r1h.tail(48).values

        sig_fast = float(r15.ewm(span=24, adjust=False).std().iloc[-1])
        sig_slow = float(r15.ewm(span=96, adjust=False).std().iloc[-1])
        exp_cono = sig_fast / max(sig_slow, 1e-12)

        z_1h = float(np.log(c1h.iloc[-1] / c1h.iloc[-2]) / max(float(r1h.ewm(span=24).std().iloc[-1]), 1e-12))
        z_4h = float(np.log(c4h.iloc[-1] / c4h.iloc[-2]) / max(float(r4h.ewm(span=24).std().iloc[-1]), 1e-12))
        ent = float(perm_entropy(c15, 24).iloc[-1])
        skew = float(r15.tail(32).skew())

        tr_1h = np.maximum(
            df1h["high"] - df1h["low"],
            np.maximum((df1h["high"] - c1h.shift(1)).abs(), (df1h["low"] - c1h.shift(1)).abs())
        )
        atr_1h = float(tr_1h.rolling(14).mean().iloc[-1])
        spread = float(tk.ask - tk.bid)
        peaje_atr1h = (spread / max(atr_1h, 1e-9)) * 100.0

        riesgo_usd = acc.balance * 0.02
        tick_val = info.trade_tick_value_loss if info.trade_tick_value_loss > 0 else info.trade_tick_value
        lote_2pct = 0.0
        if tick_val > 0 and info.trade_tick_size > 0 and atr_1h > 0:
            lote_raw = riesgo_usd / ((atr_1h / info.trade_tick_size) * tick_val)
            paso = info.volume_step if info.volume_step > 0 else 0.01
            lote_2pct = round(max(info.volume_min, np.floor(lote_raw / paso) * paso), 2)

        filas.append(
            f" {sym:<8} | Px={tk.bid:<9.{info.digits}f} | Sprd={spread:<7.{info.digits}f} | "
            f"ATR1h={atr_1h:<7.{info.digits}f} | Peaje={peaje_atr1h:4.1f}% | "
            f"Exp={exp_cono:4.2f}x | Ent={ent:5.3f} | z1h={z_1h:+5.2f} | z4h={z_4h:+5.2f} | "
            f"Skew={skew:+5.2f} | Lote(2%R)={lote_2pct:.2f}"
        )

    for f in filas:
        print(f)

    if len(retornos_h1) >= 2:
        print("\n--- MATRIZ DE CORRELACION (48H) ---")
        min_len = min(len(v) for v in retornos_h1.values())
        df_corr = pd.DataFrame({k: v[-min_len:] for k, v in retornos_h1.items()}).corr()
        print(df_corr.round(2).to_string())

    print("=" * 112)
    mt5.shutdown()

if __name__ == "__main__":
    main()
