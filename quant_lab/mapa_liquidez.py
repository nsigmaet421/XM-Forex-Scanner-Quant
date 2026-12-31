import sys
import pandas as pd
import MetaTrader5 as mt5

def mapear_liquidez_magnetica(sym: str) -> None:
    info = mt5.symbol_info(sym)
    tk = mt5.symbol_info_tick(sym)
    rm15 = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M15, 0, 200)
    rd1 = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_D1, 0, 10)
    if not info or not tk or rm15 is None or rd1 is None:
        print(f"[ERROR] Datos insuficientes para {sym}.")
        return
    dig = info.digits
    df15 = pd.DataFrame(rm15[:-1])
    dfd1 = pd.DataFrame(rd1[:-1])

    pdh, pdl = float(dfd1["high"].iloc[-1]), float(dfd1["low"].iloc[-1])
    pwh, pwl = float(dfd1["high"].tail(5).max()), float(dfd1["low"].tail(5).min())

    def calc_poc(sub):
        bins = pd.cut(sub["close"], bins=15)
        iv = sub["tick_volume"].groupby(bins, observed=False).sum().idxmax()
        return round((float(iv.left) + float(iv.right)) / 2.0, dig)

    poc_6h = calc_poc(df15.tail(24))
    poc_24h = calc_poc(df15.tail(96))
    sub48 = df15.tail(192)
    pool_high = round(float(sub48["high"].max()), dig)
    pool_low = round(float(sub48["low"].min()), dig)

    px = float(tk.bid)
    niveles = [
        ("Pool Liquidez Superior (48h High)", pool_high),
        ("Maximo Semana (PWH 5d)", pwh),
        ("Maximo Ayer (PDH)", pdh),
        ("POC Institucional 24h", poc_24h),
        ("POC Institucional 6h", poc_6h),
        ("Minimo Ayer (PDL)", pdl),
        ("Pool Liquidez Inferior (48h Low)", pool_low),
        ("Minimo Semana (PWL 5d)", pwl),
    ]
    niveles.sort(key=lambda x: x[1], reverse=True)

    print("=" * 96)
    print(f" QUANT LAB — MAPA DE IMANES DE LIQUIDEZ | {sym} | Precio Actual: {px:.{dig}f}")
    print("=" * 96)
    for nom, val in niveles:
        dist = val - px
        pos_str = "ARRIBA (Iman/Techo)" if dist > 0 else "ABAJO  (Iman/Suelo)"
        print(f"  * {nom:<36}: {val:10.{dig}f} | {pos_str} | Dist: {dist:+9.{dig}f}")
    print("=" * 96)

def main() -> None:
    activos = [sys.argv[1]] if len(sys.argv) >= 2 else ["BTCUSD#", "GOLD#"]
    if not mt5.initialize():
        print("[ERROR] Abre MT5.")
        return
    for a in activos:
        mapear_liquidez_magnetica(a)
    mt5.shutdown()

if __name__ == "__main__":
    main()