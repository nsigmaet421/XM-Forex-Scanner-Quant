import sys
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.cluster.hierarchy import leaves_list, linkage
from scipy.spatial.distance import squareform

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

class MotorRiesgoMultiActivoHRP:
    def __init__(self, riesgo_total_pct=0.015, k_sl=1.5, max_spread_ratio=0.25, max_racha_perdidas=4, max_dd_diario_pct=0.045):
        self.riesgo_total_pct = riesgo_total_pct
        self.k_sl = k_sl
        self.max_spread_ratio = max_spread_ratio
        self.max_racha_perdidas = max_racha_perdidas
        self.max_dd_diario_pct = max_dd_diario_pct

    @staticmethod
    def volatilidad_yang_zhang_pips(df_ohlc, factor_pip, ventana=20):
        cols = {c.lower(): c for c in df_ohlc.columns}
        o = df_ohlc[cols["open"]].astype(float).values
        h = df_ohlc[cols["high"]].astype(float).values
        l = df_ohlc[cols["low"]].astype(float).values
        c = df_ohlc[cols["close"]].astype(float).values
        c_prev = np.roll(c, 1)
        c_prev[0] = o[0]
        r_o = np.log(np.maximum(o / np.maximum(c_prev, 1e-12), 1e-12))
        r_c = np.log(np.maximum(c / np.maximum(o, 1e-12), 1e-12))
        r_u = np.log(np.maximum(h / np.maximum(o, 1e-12), 1e-12))
        r_d = np.log(np.maximum(l / np.maximum(o, 1e-12), 1e-12))
        rs = r_u * (r_u - r_c) + r_d * (r_d - r_c)
        n = len(df_ohlc)
        k = 0.34 / (1.34 + (ventana + 1.0) / max(ventana - 1.0, 1.0))
        sig = np.zeros(n - ventana)
        for i in range(ventana, n):
            var_o = np.var(r_o[i - ventana : i], ddof=1)
            var_c = np.var(r_c[i - ventana : i], ddof=1)
            var_rs = np.mean(rs[i - ventana : i])
            sig[i - ventana] = np.sqrt(max(var_o + k * var_c + (1.0 - k) * var_rs, 1e-12)) * c[i] * factor_pip
        return float(sig[-1]), float(np.percentile(sig, 10)), float(np.percentile(sig, 90))

    @staticmethod
    def _varianza_cluster(cov, items):
        cov_sub = cov[np.ix_(items, items)]
        inv_diag = 1.0 / np.maximum(np.diag(cov_sub), 1e-18)
        pesos = inv_diag / np.sum(inv_diag)
        return float(pesos @ cov_sub @ pesos)

    def calcular_pesos_hrp(self, df_retornos):
        activos = list(df_retornos.columns)
        k_act = len(activos)
        if k_act == 1:
            return {activos[0]: 1.0}
        cov = df_retornos.cov().values
        corr = np.nan_to_num(df_retornos.corr().values, nan=0.0)
        np.fill_diagonal(corr, 1.0)
        dist = np.sqrt(np.clip(0.5 * (1.0 - corr), 0.0, 1.0))
        np.fill_diagonal(dist, 0.0)
        orden = list(leaves_list(linkage(squareform(dist, checks=False), method="single")))
        pesos = np.ones(k_act)
        clusters = [orden]
        while clusters:
            nuevos = []
            for sub in clusters:
                if len(sub) > 1:
                    m = len(sub) // 2
                    izq, der = sub[:m], sub[m:]
                    vi, vd = self._varianza_cluster(cov, izq), self._varianza_cluster(cov, der)
                    alpha = 1.0 - vi / max(vi + vd, 1e-18)
                    pesos[izq] *= alpha
                    pesos[der] *= 1.0 - alpha
                    if len(izq) > 1: nuevos.append(izq)
                    if len(der) > 1: nuevos.append(der)
            clusters = nuevos
        return {activos[i]: round(float(pesos[i]), 4) for i in range(k_act)}
    def asignar_ordenes_multiactivo(self, balance_usd, dd_diario_actual_pct, racha_perdidas_actual, datos_activos, df_retornos_sincronos):
        if dd_diario_actual_pct >= self.max_dd_diario_pct:
            return {"estado_global": "BLOQUEADO_DD_DIARIO", "ordenes": {}}
        if racha_perdidas_actual >= self.max_racha_perdidas:
            return {"estado_global": "BLOQUEADO_RACHA_PERDIDAS", "ordenes": {}}

        pesos_hrp = self.calcular_pesos_hrp(df_retornos_sincronos)
        ordenes = {}
        for sym, info in datos_activos.items():
            w = pesos_hrp.get(sym, 0.0)
            if w <= 0:
                continue
            sig_pips, p10, p90 = self.volatilidad_yang_zhang_pips(info["ohlc"], info["factor_pip"], info.get("ventana", 20))
            if sig_pips < p10:
                ordenes[sym] = {"accion": "OMITIR_BAJA_VOL (<P10)", "peso_hrp": w, "lotes": 0.0}
                continue
            f_turb = 0.5 if sig_pips > p90 else 1.0
            nota = "ALTA_VOL_P90_RECORTE_50" if sig_pips > p90 else "NORMAL"
            sl_pips = self.k_sl * sig_pips
            if float(info["spread_pips"]) > sl_pips * self.max_spread_ratio:
                ordenes[sym] = {"accion": "OMITIR_SPREAD_ALTO", "peso_hrp": w, "lotes": 0.0}
                continue

            riesgo_usd = balance_usd * self.riesgo_total_pct * w * f_turb
            val_pip = float(info["valor_pip_1lote_usd"])
            lotes_teo = riesgo_usd / max(sl_pips * val_pip, 1e-12)
            step = float(info.get("lot_step", 0.01))
            lmin = float(info.get("lot_min", 0.01))
            lotes = float(np.floor(lotes_teo / step) * step)

            if lotes < lmin:
                r_min = lmin * sl_pips * val_pip
                if r_min <= riesgo_usd * 1.25:
                    lotes = lmin
                    nota += "_LOT_MIN_AJUSTADO"
                else:
                    ordenes[sym] = {"accion": "OMITIR_CAPITAL_INSUFICIENTE_SL", "peso_hrp": w, "riesgo_min_usd": round(r_min, 2), "lotes": 0.0}
                    continue

            r_real = lotes * sl_pips * val_pip
            ordenes[sym] = {
                "accion": f"EJECUTAR ({nota})",
                "peso_hrp": w,
                "sigma_yz_pips": round(sig_pips, 2),
                "sl_pips": round(sl_pips, 1),
                "lotes": round(lotes, 2),
                "riesgo_usd": round(r_real, 2),
                "riesgo_pct": round((r_real / balance_usd) * 100.0, 2),
            }
        return {"estado_global": "ACTIVO", "ordenes": ordenes}

def metrologia_hrp_poka_yoke() -> None:
    df_g = pd.read_csv("quant_lab/data_cache/GOLD_H1.csv").iloc[-120:].reset_index(drop=True)
    df_o = pd.read_csv("quant_lab/data_cache/OILCash_H1.csv").iloc[-120:].reset_index(drop=True)
    df_u = pd.read_csv("quant_lab/data_cache/US30Cash_H1.csv").iloc[-120:].reset_index(drop=True)
    rets = pd.DataFrame({
        "GOLD#": np.log(df_g["close"] / df_g["close"].shift(1)).fillna(0.0),
        "OILCash#": np.log(df_o["close"] / df_o["close"].shift(1)).fillna(0.0),
        "US30Cash#": np.log(df_u["close"] / df_u["close"].shift(1)).fillna(0.0),
    })
    cartera = {
        "GOLD#": {"ohlc": df_g, "factor_pip": 100.0, "spread_pips": 25.0, "valor_pip_1lote_usd": 1.0, "lot_min": 0.01, "lot_step": 0.01},
        "OILCash#": {"ohlc": df_o, "factor_pip": 100.0, "spread_pips": 3.0, "valor_pip_1lote_usd": 10.0, "lot_min": 0.01, "lot_step": 0.01},
        "US30Cash#": {"ohlc": df_u, "factor_pip": 1.0, "spread_pips": 2.5, "valor_pip_1lote_usd": 1.0, "lot_min": 0.01, "lot_step": 0.01},
    }
    motor = MotorRiesgoMultiActivoHRP(riesgo_total_pct=0.015, k_sl=1.5)
    res = motor.asignar_ordenes_multiactivo(896.60, 0.0, 0, cartera, rets)
    assert res["estado_global"] == "ACTIVO"
    assert motor.asignar_ordenes_multiactivo(896.60, 0.0, 4, cartera, rets)["estado_global"] == "BLOQUEADO_RACHA_PERDIDAS"

    print("=" * 102)
    print(" [METROLOGIA HRP + VOLATILITY TARGETING + POKA-YOKE: 2/2 PASS] ($896.60 USD | RIESGO 1.5%)")
    print("=" * 102)
    for sym, info in res["ordenes"].items():
        print(f"  * {sym:<10} -> Peso HRP={info['peso_hrp']*100:5.1f}% | {info['accion']} | Lotes={info.get('lotes', 0.0)} | Riesgo=${info.get('riesgo_usd', 0.0):.2f}")
    print("=" * 102)

if __name__ == "__main__":
    metrologia_hrp_poka_yoke()
