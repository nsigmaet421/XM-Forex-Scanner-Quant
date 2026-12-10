import MetaTrader5 as mt5
import numpy as np, pandas as pd
from xm_forex import history, data

print("=" * 84)
print(" MEDIDOR DE DESVIACION ESTANDAR, CAMBIO DEL DIA Y RIESGO DE LIQUIDACION XM")
print("=" * 84)

usdmxn, _ = data.usd_mxn()
capital_mxn = 3000.0
leverage = 100.0
stop_out_level = 0.20  # 20% Stop-Out en XM

for pair, sym_mt5 in [("USD/JPY", "USDJPY#"), ("USD/CHF", "USDCHF#")]:
    d4 = history.load_history(pair, "4h")
    d1 = history.load_history(pair, "1day")
    if d4.empty or d1.empty:
        continue

    # 1. Desviacion estandar y rangos reales en 15 anos (en pips)
    pip = 0.01 if "JPY" in pair else 0.0001
    px_now = float(d4["close"].iloc[-1])

    d1_ret = d1["close"].pct_change().dropna()
    sd_daily_pct = float(d1_ret.std()) * 100.0
    sd_daily_pips = float(d1_ret.std() * px_now / pip)
    daily_ranges_pips = ((d1["high"] - d1["low"]) / pip).to_numpy(float)

    # Excursiones maximas adversas empiricas (15 anos) en 4h, 24h (6 velas 4H) y 5 dias (30 velas 4H)
    hi4, lo4, op4 = d4["high"].to_numpy(float), d4["low"].to_numpy(float), d4["open"].to_numpy(float)
    def max_adverse_pips(bars_ahead):
        n = len(op4) - bars_ahead
        adv = np.zeros(n)
        for i in range(n):
            # Peor movimiento direccional (maximo entre subida o bajada desde apertura)
            up = (hi4[i:i+bars_ahead].max() - op4[i]) / pip
            dn = (op4[i] - lo4[i:i+bars_ahead].min()) / pip
            adv[i] = max(up, dn)
        return adv

    adv_4h = max_adverse_pips(1)
    adv_24h = max_adverse_pips(6)
    adv_5d = max_adverse_pips(30)

    # 2. Medicion en tiempo real de que tan cambiante esta el dia de hoy (MT5)
    today_range_pips = 0.0
    today_pct_rank = 50.0
    if mt5.initialize() and mt5.symbol_select(sym_mt5, True):
        r_m1 = mt5.copy_rates_from_pos(sym_mt5, mt5.TIMEFRAME_M1, 0, 1440)
        if r_m1 is not None and len(r_m1) > 60:
            df_m1 = pd.DataFrame(r_m1)
            df_m1["dt"] = pd.to_datetime(df_m1["time"], unit="s", utc=True)
            today_df = df_m1[df_m1["dt"].dt.date == df_m1["dt"].iloc[-1].date()]
            if len(today_df) > 0:
                today_range_pips = float((today_df["high"].max() - today_df["low"].min()) / pip)
                today_pct_rank = float((daily_ranges_pips < today_range_pips).mean() * 100.0)
        mt5.shutdown()

    reg_hoy = "EXPLOSIVO/CISNE NEGRO" if today_pct_rank >= 85 else ("MOVIDO" if today_pct_rank >= 60 else ("NORMAL" if today_pct_rank >= 30 else "CALMA"))

    print(f"\n>>> ACTIVO: {pair} (Precio: {px_now:.3f} | USD/MXN: {usdmxn:.2f})")
    print(f"    Desviacion Estandar Diaria (1 sigma) : {sd_daily_pct:.2f}% = +/- {sd_daily_pips:.1f} pips")
    print(f"    Rango Diario Real (15 anos)          : Mediana P50={np.percentile(daily_ranges_pips,50):.0f} pips | P90={np.percentile(daily_ranges_pips,90):.0f} pips | P99={np.percentile(daily_ranges_pips,99):.0f} pips")
    print(f"    Termometro HOY (Rango acumulado)     : {today_range_pips:.1f} pips (Percentil {today_pct_rank:.0f}% -> DIA {reg_hoy})")
    print(f"\n    {'Lote Micro':11s} | {'Margen MXN':11s} | {'Pips a Liquidar':16s} | {'Prob Liq 4H':12s} | {'Prob Liq 24H':13s} | {'Prob Liq 5 Dias':15s}")
    print("    " + "-" * 86)

    # Valor de 1 pip en MXN por cada 1.00 lote Micro (1,000 unidades)
    pip_val_1micro_mxn = (1000.0 * pip / px_now) * usdmxn if "JPY" in pair else (1000.0 * pip / px_now) * usdmxn
    margin_1micro_mxn = (1000.0 / leverage) * usdmxn

    for lot in (0.35, 1.0, 3.0, 5.0, 10.0):
        margin_used = lot * margin_1micro_mxn
        if margin_used >= capital_mxn:
            continue
        equity_stopout = stop_out_level * margin_used
        max_loss_mxn = capital_mxn - equity_stopout
        pips_to_liq = max_loss_mxn / (lot * pip_val_1micro_mxn)

        p4 = float((adv_4h >= pips_to_liq).mean() * 100.0)
        p24 = float((adv_24h >= pips_to_liq).mean() * 100.0)
        p5d = float((adv_5d >= pips_to_liq).mean() * 100.0)
        tag = " (Tu bot v15.1)" if lot == 0.35 else ""
        print(f"    {lot:6.2f} Mic  | ${margin_used:8.0f}   | {pips_to_liq:11.0f} pips | {p4:10.2f}%  | {p24:11.2f}%  | {p5d:13.2f}%{tag}")
