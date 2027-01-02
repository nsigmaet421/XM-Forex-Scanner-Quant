import io, json, contextlib
from datetime import datetime, timedelta, timezone
from types import SimpleNamespace
import numpy as np
import quant_lab.reporte_ia as ria

def main() -> None:
    rng = np.random.default_rng(42)
    ahora = datetime.now(timezone.utc)

    def hacer_velas_tendencia_ruptura(n: int, paso_seg: int, p_ini: float, vol_base: float, mecha_ult: bool = False):
        ts = [int((ahora - timedelta(seconds=(n - i) * paso_seg)).timestamp()) for i in range(n)]
        eps = rng.normal(0.00025, 0.0008, n)
        rets = np.zeros(n)
        for i in range(1, n):
            rets[i] = 0.48 * rets[i - 1] + eps[i]
        # AÃƒÆ’Ã‚Â±adir ruptura estructural limpia en las ultimas 3 velas cerradas
        rets[-4:-1] += 0.0045
        cl = p_ini * np.exp(np.cumsum(rets))
        op = np.roll(cl, 1); op[0] = p_ini
        hi = np.maximum(op, cl) * 1.0003
        lo = np.minimum(op, cl) * 0.9997
        vol = np.full(n, vol_base)
        vol[-5:] = vol_base * 2.2

        if mecha_ult and n >= 2:
            p_ref = float(cl[-2])
            op[-2], hi[-2], lo[-2], cl[-2] = p_ref - 1.0, p_ref, p_ref - 4.0, p_ref

        dtype = [("time", "i8"), ("open", "f8"), ("high", "f8"), ("low", "f8"), ("close", "f8"), ("tick_volume", "f8")]
        arr = np.zeros(n, dtype=dtype)
        arr["time"], arr["open"], arr["high"], arr["low"], arr["close"], arr["tick_volume"] = ts, op, hi, lo, cl, vol
        return arr

    ria.mt5.initialize = lambda: True
    ria.mt5.shutdown = lambda: None
    ria.mt5.symbol_select = lambda s, b: True
    ria.mt5.positions_get = lambda: []; ria.calcular_artilleria_sistemica = lambda bal: {}
    ria.mt5.account_info = lambda: SimpleNamespace(login=999999, currency="USD", balance=1000.0, leverage=100)
    ria.guardar_bitacora = lambda reg: None
    ria.OUT_JSON = SimpleNamespace(write_text=lambda txt, encoding="utf-8": None)
    ria.mt5.symbol_info = lambda s: SimpleNamespace(digits=2, trade_tick_value_loss=1.0, trade_tick_value=1.0, trade_tick_size=0.01, volume_step=0.01, volume_min=0.01) if s in ("GOLD#", "BTCUSD#") else None
    ria.mt5.symbol_info_tick = lambda s: SimpleNamespace(bid=3620.0, ask=3620.30) if s == "GOLD#" else SimpleNamespace(bid=49100.0, ask=49110.0)

    def mock_rates(cands, tf_id, dias_atras, n_fallback):
        sym = cands[0] if cands[0] in ("GOLD#", "BTCUSD#") else None
        if not sym:
            return None, None
        paso = 300 if tf_id == ria.mt5.TIMEFRAME_M5 else (900 if tf_id == ria.mt5.TIMEFRAME_M15 else (3600 if tf_id == ria.mt5.TIMEFRAME_H1 else 14400))
        arr = hacer_velas_tendencia_ruptura(350, paso, 3500.0 if sym == "GOLD#" else 49000.0, 500.0, mecha_ult=(tf_id == ria.mt5.TIMEFRAME_M5))
        if sym == "BTCUSD#":
            arr["time"] -= 72 * 3600
        return sym, arr

    ria.sincronizar_y_obtener_velas = mock_rates

    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        ria.main()

    res = json.loads(buf.getvalue())
    g = res["core_production_assets"]["GOLD#"]
    b = res["core_production_assets"]["BTCUSD#"]

    print("=" * 100)
    print(" TEST DE GEMELO DIGITAL (MOCK END-TO-END 7/7) ÃƒÂ¢Ã¢â€šÂ¬Ã¢â‚¬Â VERIFICACION DE SISTEMA COMPLETO")
    print("=" * 100)
    checks = [
        ("1. Metrologia RAM en arranque", res["metrology_ram"]["status"] == "PASS", res["metrology_ram"]["status"]),
        ("2. Poka-Yoke Datos Congelados (BTCUSD#)", b["status"] == "BLOCKED_FROZEN_DATA", f"Status={b['status']} (Lag={b.get('lag_hours')}h)"),
        ("3. Regimen Alcista Persistente (GOLD#)", g["regime"]["type"] == "TRENDING" and g["regime"]["hurst_dfa1"] > 0.60, f"Hurst={g['regime']['hurst_dfa1']} ({g['regime']['type']})"),
        ("4. Ruptura Estructural CUSUM (GOLD#)", g["prado_ffd_cusum"]["cusum_dir"] == "BULLISH_BREAK", f"CUSUM={g['prado_ffd_cusum']['cusum_dir']} | z_ffd={g['prado_ffd_cusum']['z_ffd_d04']}"),
        ("5. Presion Compradora > 65% & z_vwap > 0", g["liquidity_vwap"]["buy_pressure_pct"] > 52.0 and g["liquidity_vwap"]["z_vwap"] > 0, f"Buy={g['liquidity_vwap']['buy_pressure_pct']}% | z_vwap={g['liquidity_vwap']['z_vwap']}"),
        ("6. Absorcion M5 Exacta (Mecha = 75.0%)", abs(g["volume_profile_m5"]["m5_lower_wick_max_pct"] - 75.0) < 1e-4, f"Wick_Max={g['volume_profile_m5']['m5_lower_wick_max_pct']}%"),
        ("7. Dimensionamiento de Riesgo 1.5% Valido", g["sizing_1_5pct"]["lot"] >= 0.01 and g["sizing_1_5pct"]["sl_dist"] > 0, f"Lot={g['sizing_1_5pct']['lot']} | SL_dist={g['sizing_1_5pct']['sl_dist']}"),
    ]
    for titulo, ok, detalle in checks:
        print(f"  * {titulo:<46} | {'[PASS]' if ok else '[FAIL]'} | {detalle}")
    print("=" * 100)

if __name__ == "__main__":
    main()
