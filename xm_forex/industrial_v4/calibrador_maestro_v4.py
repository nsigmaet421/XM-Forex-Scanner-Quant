"""
LADRILLO 7 (PRODUCCION REAL): CALIBRADOR MAESTRO PERIODICO (S&OP / KAIZEN)
--------------------------------------------------------------------------
Conecta con MetaTrader 5, extrae velas reales M15 + H1 de los activos Clase AX
(USDJPY#, CADJPY#, GBPJPY#), reconstruye eventos estructurales y calibra
simultaneamente los 4 motores estadisticos (EVT-LP, Hawkes 3x3, SPC y Bellman 250),
persistiendo sus parametros JSON en logs/.
"""
from dataclasses import dataclass
from typing import Dict, List
import numpy as np
import pandas as pd

try:
    import MetaTrader5 as mt5
except ImportError:
    mt5 = None

from xm_forex.industrial_v4.evt_quantile_sl import MotorEVTQuantile
from xm_forex.industrial_v4.hawkes_multivariado import MotorHawkesMultivariado
from xm_forex.industrial_v4.spc_hotelling_nelson import ControladorSPCMultivariado
from xm_forex.industrial_v4.bellman_ssp import SolucionadorBellmanSSP

ACTIVOS_CLASE_AX = ("USDJPY#", "CADJPY#", "GBPJPY#")

@dataclass
class ResumenCalibracionMaestra:
    activos_calibrados: int
    total_eventos_m15: int
    radio_espectral_hawkes: float
    mu_r_spc: float
    sigma_r_spc: float
    pi_bellman_150usd: float
    trades_ssp_20x: float

class CalibradorMaestroV4:
    """Pipeline unificado de estimacion econometrica y persistencia para Fabrica v4.0."""

    def __init__(self, velas_m15: int = 5000, velas_h1: int = 1500):
        self.velas_m15 = velas_m15
        self.velas_h1 = velas_h1
        self.evt = MotorEVTQuantile(tau_sl=0.90, umbral_pot_q=0.80)
        self.hawkes = MotorHawkesMultivariado(activos=ACTIVOS_CLASE_AX)
        self.spc = ControladorSPCMultivariado()
        self.bellman = SolucionadorBellmanSSP(capital_inicial_usd=150.0, meta_20x_usd=3000.0, n_estados=250)

    def ejecutar_calibracion_completa(self) -> ResumenCalibracionMaestra:
        if mt5 is None or not mt5.initialize():
            raise RuntimeError("MetaTrader 5 no esta disponible o abierto para calibracion.")

        eventos_hawkes_min: Dict[str, List[float]] = {s: [] for s in ACTIVOS_CLASE_AX}
        matriz_spc: List[List[float]] = []
        retornos_globales_r: List[float] = []
        t0_global = None
        horizonte_min = 10000.0
        activos_ok = 0

        try:
            for s in ACTIVOS_CLASE_AX:
                sym = s if mt5.symbol_info(s) else s.replace("#", "")
                if not mt5.symbol_select(sym, True):
                    continue
                info = mt5.symbol_info(sym)
                r15 = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M15, 0, self.velas_m15)
                rh1 = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_H1, 0, self.velas_h1)
                if r15 is None or rh1 is None or len(r15) < 300:
                    continue

                df = pd.DataFrame(r15)
                df["dt"] = pd.to_datetime(df["time"], unit="s", utc=True)
                if t0_global is None:
                    t0_global = df["dt"].iloc[0]
                horizonte_min = max(horizonte_min, (df["dt"].iloc[-1] - t0_global).total_seconds() / 60.0)

                df["ret"] = df["close"].pct_change().fillna(0.0)
                df["f_stat"] = df["ret"].rolling(12).var() / (df["ret"].rolling(60).var() + 1e-12)
                df["atr14"] = (df["high"] - df["low"]).rolling(14).mean()
                df["atr60"] = (df["high"] - df["low"]).rolling(60).mean()
                df["vol_rel"] = df["atr14"] / (df["atr60"] + 1e-9)
                df["ker"] = (df["close"] - df["close"].shift(10)).abs() / ((df["close"] - df["close"].shift(1)).abs().rolling(10).sum() + 1e-9)
                df["ema20"] = df["close"].ewm(span=20).mean()
                df["ema50"] = df["close"].ewm(span=50).mean()

                df_h1 = pd.DataFrame(rh1)
                df_h1["dt"] = pd.to_datetime(df_h1["time"], unit="s", utc=True)
                df_h1["h1_dir"] = np.where(df_h1["close"].ewm(span=20).mean() > df_h1["close"].ewm(span=50).mean(), 1, -1)
                df = pd.merge_asof(df.sort_values("dt"), df_h1[["dt", "h1_dir"]].sort_values("dt"), on="dt", direction="backward")

                perd_r, mae_w, ker_w, vol_w = [], [], [], []
                i = 70
                while i < len(df) - 32:
                    row = df.iloc[i]
                    if row["dt"].weekday() <= 3 and (6 <= row["dt"].hour <= 15) and row["atr14"] > 0:
                        dir_m15 = 1 if row["ema20"] > row["ema50"] else -1
                        if row["f_stat"] >= 1.75 and (dir_m15 == row["h1_dir"]) and row["ker"] >= 0.28:
                            es_c = (dir_m15 == 1)
                            entry = float(row["close"])
                            r_dist = float(row["atr14"]) * 1.45
                            sl = entry - r_dist if es_c else entry + r_dist
                            p1 = p2 = False
                            mae_atr = 0.0
                            r_exit = 0.0

                            for j in range(i + 1, min(i + 32, len(df))):
                                hi, lo, cl = float(df.iloc[j]["high"]), float(df.iloc[j]["low"]), float(df.iloc[j]["close"])
                                best = hi if es_c else lo
                                worst = lo if es_c else hi
                                adv = (entry - worst) if es_c else (worst - entry)
                                mae_atr = max(mae_atr, adv / float(row["atr14"]))
                                r_now = ((best - entry) / r_dist) if es_c else ((entry - best) / r_dist)
                                if (es_c and worst <= sl) or ((not es_c) and worst >= sl):
                                    r_exit = ((sl - entry) / r_dist) if es_c else ((entry - sl) / r_dist)
                                    break
                                if r_now >= 1.00 and not p1:
                                    sl = entry + 0.25 * r_dist if es_c else entry - 0.25 * r_dist
                                    p1 = True
                                if r_now >= 1.85 and not p2:
                                    sl = entry + 1.35 * r_dist if es_c else entry - 1.35 * r_dist
                                    p2 = True
                                if r_now >= 3.00:
                                    cand = cl - 0.50 * float(row["atr14"]) if es_c else cl + 0.50 * float(row["atr14"])
                                    sl = max(sl, cand) if es_c else min(sl, cand)
                            else:
                                cl_end = float(df.iloc[min(i + 31, len(df) - 1)]["close"])
                                r_exit = ((cl_end - entry) / r_dist) if es_c else ((entry - cl_end) / r_dist)

                            r_net = r_exit - 0.12
                            mult = 1.0 + (1.80 if (p1 and r_net > 0.25) else 0.0) + (0.90 if (p2 and r_net > 0.25) else 0.0)
                            retornos_globales_r.append(r_net * mult)
                            matriz_spc.append([float(info.spread), 6.0, mae_atr / 1.45])

                            if r_net > 0.30:
                                mae_w.append(mae_atr)
                                ker_w.append(float(row["ker"]))
                                vol_w.append(float(row["vol_rel"]))
                            elif r_net < 0:
                                perd_r.append(abs(r_net))
                                t_min = max(0.0, (row["dt"] - t0_global).total_seconds() / 60.0)
                                eventos_hawkes_min[s].append(t_min)
                            i += 12
                            continue
                    i += 1

                self.evt.calibrar_activo(s, perd_r, mae_w, ker_w, vol_w)
                activos_ok += 1
        finally:
            mt5.shutdown()

        cal_hk = self.hawkes.calibrar_mle_conjunto(eventos_hawkes_min, horizonte_min)
        lb_spc = self.spc.calibrar_linea_base(matriz_spc, retornos_globales_r)
        self.bellman.resolver_y_persistir(retornos_globales_r)
        dec_ini = self.bellman.consultar_politica(150.0, 0.0, False)

        return ResumenCalibracionMaestra(
            activos_calibrados=activos_ok,
            total_eventos_m15=len(retornos_globales_r),
            radio_espectral_hawkes=cal_hk.radio_espectral,
            mu_r_spc=lb_spc.mu_r,
            sigma_r_spc=lb_spc.sigma_r,
            pi_bellman_150usd=dec_ini.fraccion_optima_pi,
            trades_ssp_20x=dec_ini.trades_esperados_a_20x,
        )

if __name__ == "__main__":
    res = CalibradorMaestroV4().ejecutar_calibracion_completa()
    print("=== CALIBRACION MAESTRA COMPLETADA ===", res)
