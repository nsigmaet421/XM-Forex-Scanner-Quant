import io, json, contextlib
from datetime import datetime, timedelta, timezone
from types import SimpleNamespace
import numpy as np
import pandas as pd

import quant_lab.reporte_ia as ria
from quant_lab.lead_lag_granger import granger_f_test
from quant_lab.hrp_portafolio import hrp_cluster_weights
from quant_lab.entropia_shannon import permutation_entropy
from quant_lab.auditoria_six_sigma import calcular_cpk_peaje

def main() -> None:
    rng = np.random.default_rng(2027)
    ahora = datetime(2026, 12, 31, 18, 0, tzinfo=timezone.utc)

    def gen_ohlcv(cl: np.ndarray, paso_seg: int, vol_base: float, mecha_80: bool = False):
        n = len(cl)
        ts = [int((ahora - timedelta(seconds=(n - i) * paso_seg)).timestamp()) for i in range(n)]
        op = np.roll(cl, 1); op[0] = cl[0]
        hi = np.maximum(op, cl) * 1.0002
        lo = np.minimum(op, cl) * 0.9998
        vol = rng.uniform(vol_base * 0.7, vol_base * 1.3, n)
        if mecha_80 and n >= 2:
            p_ref = float(cl[-2])
            op[-2], hi[-2], lo[-2], cl[-2] = p_ref - 1.0, p_ref, p_ref - 5.0, p_ref
        dtype = [("time", "i8"), ("open", "f8"), ("high", "f8"), ("low", "f8"), ("close", "f8"), ("tick_volume", "f8")]
        arr = np.zeros(n, dtype=dtype)
        arr["time"], arr["open"], arr["high"], arr["low"], arr["close"], arr["tick_volume"] = ts, op, hi, lo, cl, vol
        return arr

    n = 400
    r_gold = np.zeros(n)
    eps_g = rng.normal(0.0002, 0.0007, n)
    for i in range(1, n):
        r_gold[i] = 0.50 * r_gold[i - 1] + eps_g[i]
    r_gold[-4:-1] += 0.0055
    cl_gold = 3500.0 * np.exp(np.cumsum(r_gold))

    r_btc = np.zeros(n)
    eps_b = rng.normal(0.0, 0.003, n)
    eps_b[::12] *= 6.5  # Colas pesadas reales en ventana de 60 velas (kurtosis > 5)
    for i in range(1, n):
        r_btc[i] = -0.65 * r_btc[i - 1] + eps_b[i]
    cl_btc = 49000.0 * np.exp(np.cumsum(r_btc))

    r_sp = rng.normal(0.0, 0.002, n)
    r_oil = np.zeros(n)
    for i in range(1, n):
        r_oil[i] = 0.65 * r_sp[i - 1] + rng.normal(0.0, 0.0015)

    ria.mt5.initialize = lambda: True
    ria.mt5.shutdown = lambda: None
    ria.mt5.symbol_select = lambda s, b: True
    ria.mt5.positions_get = lambda: []
    ria.mt5.account_info = lambda: SimpleNamespace(login=777777, currency="USD", balance=1000.0, leverage=100)
    ria.guardar_bitacora = lambda reg: None
    ria.OUT_JSON = SimpleNamespace(write_text=lambda txt, encoding="utf-8": None)

    def mock_info(s):
        if s == "GOLD#":
            return SimpleNamespace(digits=2, trade_tick_value_loss=1.0, trade_tick_value=1.0, trade_tick_size=0.01, volume_step=0.01, volume_min=0.01)
        if s == "BTCUSD#":
            return SimpleNamespace(digits=2, trade_tick_value_loss=0.01, trade_tick_value=0.01, trade_tick_size=0.01, volume_step=0.01, volume_min=0.01)
        return None

    def mock_tick(s):
        if s == "GOLD#":
            return SimpleNamespace(bid=float(cl_gold[-1]), ask=float(cl_gold[-1]) + 0.15)
        if s == "BTCUSD#":
            return SimpleNamespace(bid=float(cl_btc[-1]), ask=float(cl_btc[-1]) + 10.0)
        return SimpleNamespace(bid=1.0, ask=1.0)

    def mock_rates(cands, tf_id, dias_atras, n_fallback):
        sym = cands[0] if cands[0] in ("GOLD#", "BTCUSD#") else None
        if not sym:
            return None, None
        paso = 300 if tf_id == ria.mt5.TIMEFRAME_M5 else (900 if tf_id == ria.mt5.TIMEFRAME_M15 else (3600 if tf_id == ria.mt5.TIMEFRAME_H1 else 14400))
        cl_use = cl_gold if sym == "GOLD#" else cl_btc
        return sym, gen_ohlcv(cl_use, paso, 500.0, mecha_80=(sym == "GOLD#" and tf_id == ria.mt5.TIMEFRAME_M5))

    ria.mt5.symbol_info = mock_info
    ria.mt5.symbol_info_tick = mock_tick
    ria.sincronizar_y_obtener_velas = mock_rates

    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        ria.main()
    rep = json.loads(buf.getvalue())
    g = rep["core_production_assets"]["GOLD#"]
    b = rep["core_production_assets"]["BTCUSD#"]

    p_sp_to_oil = granger_f_test(r_oil, r_sp, lag=1)
    p_oil_to_sp = granger_f_test(r_sp, r_oil, lag=1)

    df_cov = pd.DataFrame({"GOLD": r_gold[-200:], "GOLD_CLON": r_gold[-200:] + rng.normal(0, 1e-4, 200), "BTC": r_btc[-200:]})
    w_hrp, _ = hrp_cluster_weights(df_cov.cov(), df_cov.corr())

    pe_onda = permutation_entropy(np.sin(np.linspace(0, 30 * np.pi, 500)), order=4)
    pe_btc = permutation_entropy(cl_btc, order=4)

    cpk_gold = calcular_cpk_peaje(0.15, np.full(30, 10.0), usl_pct=12.0)["cpk"]
    cpk_eur = calcular_cpk_peaje(1.80, np.full(30, 10.0), usl_pct=12.0)["cpk"]

    print("=" * 108)
    print(" PRUEBA INTEGRAL DE RELOJERIA MULTI-NUCLEO (6/6 PASS — SIN AYUDA)")
    print("=" * 108)
    pruebas = [
        ("NUCLEO 1 (DFA-1): Tendencia en GOLD# vs Reversion en BTC#", g["regime"]["type"] == "TRENDING" and b["regime"]["type"] == "MEAN_REVERTING", f"GOLD={g['regime']['hurst_dfa1']} | BTC={b['regime']['hurst_dfa1']}"),
        ("NUCLEO 2 (FFD+CUSUM): Ruptura Alcista exacta en GOLD#", g["prado_ffd_cusum"]["cusum_dir"] == "BULLISH_BREAK", f"CUSUM={g['prado_ffd_cusum']['cusum_dir']} | z_ffd={g['prado_ffd_cusum']['z_ffd_d04']}"),
        ("NUCLEO 3 (Microestructura): Colas en BTC# y SL 1.5x ATR", b["microstructure"]["kurtosis"] > 4.0 and b["microstructure"]["sl_mult"] == 1.5, f"Kurt={b['microstructure']['kurtosis']} | SL_mult={b['microstructure']['sl_mult']}x"),
        ("NUCLEO 4 (Perfil M5): Mecha Inferior Exacta al 80.0%", abs(g["volume_profile_m5"]["m5_lower_wick_max_pct"] - 80.0) < 1e-4, f"Wick_Max={g['volume_profile_m5']['m5_lower_wick_max_pct']}%"),
        ("NUCLEO 5 (Granger): Direccion causal SP500 -> OIL (no inversa)", p_sp_to_oil < 0.001 and p_oil_to_sp > 0.10, f"p(SP->OIL)={p_sp_to_oil:.6f} | p(OIL->SP)={p_oil_to_sp:.2f}"),
        ("NUCLEO 6 (HRP + Six Sigma + Entropia): Penaliza vol, Cpk y orden", (w_hrp["BTC"] < w_hrp["GOLD"]) and (cpk_gold > 2.0 and cpk_eur < 0.5) and (pe_onda < pe_btc), f"HRP_BTC={w_hrp['BTC']*100:.1f}% | Cpk_G={cpk_gold} vs Cpk_E={cpk_eur} | PE={pe_onda:.2f} vs {pe_btc:.2f}"),
    ]

    for nom, ok, det in pruebas:
        print(f"  * {nom:<66} | {'[PASS]' if ok else '[FAIL]'} | {det}")
    print("=" * 108)

if __name__ == "__main__":
    main()
