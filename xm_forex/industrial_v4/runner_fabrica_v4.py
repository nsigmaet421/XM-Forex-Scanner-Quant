"""
LADRILLO 8 (PRODUCCION REAL): RUNNER OPERATIVO FABRICA CUANTITATIVA v4.0
-------------------------------------------------------------------------
Motor de ejecucion en vivo con lectura nativa de cuenta XM (Micro / Standard),
despacho TOC Drum-Buffer-Rope, split-orders, Break-Even atomico Jidoka,
piramidacion PYR1/PYR2, Cross-Docking 2.5x y bitacora auditada JSONL.
"""
from datetime import datetime, timezone
import json
import math
from pathlib import Path
import time
from typing import Dict, List, Optional
import numpy as np
import pandas as pd

try:
    import MetaTrader5 as mt5
except ImportError:
    mt5 = None

from xm_forex.industrial_v4.apics_knapsack import EspecificacionActivoXM
from xm_forex.industrial_v4.orquestador_fabrica_v4 import ACTIVOS_CLASE_AX if False else None
from xm_forex.industrial_v4.orquestador_fabrica_v4 import CLASE_AX_CONFIG, FabricaCuantitativaV4

MAGIC_FABRICA_V4 = 88202604
MODO_EJECUCION = "AUDITORIA_SIMULADA"  # Cambiar a "ENVIO_MT5_REAL" solo tras auditoria SDCA

class RunnerFabricaV4:
    """Ciclo operativo industrial para XM Ultra Low Micro / Standard."""

    def __init__(self, capital_base_usd: float = 150.0, meta_20x_usd: float = 3000.0):
        base_dir = Path(__file__).resolve().parent.parent.parent
        self.logs_dir = base_dir / "logs"
        self.logs_dir.mkdir(parents=True, exist_ok=True)
        self.state_path = self.logs_dir / "fabrica_v4_state.json"
        self.audit_path = self.logs_dir / "fabrica_v4_operaciones.jsonl"

        self.fabrica = FabricaCuantitativaV4(capital_inicial_usd=capital_base_usd, meta_20x_usd=meta_20x_usd)
        self.estado = self._cargar_estado(capital_base_usd)

    def _cargar_estado(self, cap_ini: float) -> dict:
        if self.state_path.exists():
            try:
                return json.loads(self.state_path.read_text(encoding="utf-8"))
            except Exception:
                pass
        st = {
            "capital_inicial_usd": cap_ini,
            "boveda_pareto_usd": 0.0,
            "principal_rescatado": False,
            "retornos_vivos_q": [],
            "mfe_vivos": [],
            "spikes_jpy_min": {"USDJPY#": [], "CADJPY#": [], "GBPJPY#": []},
            "ultima_vela_procesada": {},
        }
        self._guardar_estado(st)
        return st

    def _guardar_estado(self, st: dict) -> None:
        self.state_path.write_text(json.dumps(st, indent=2), encoding="utf-8")

    def _registrar_auditoria(self, evento: dict) -> None:
        evento["timestamp_utc"] = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
        with self.audit_path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(evento, ensure_ascii=False) + "\n")

    def _leer_sensores_activo(self, sym_base: str) -> Optional[dict]:
        sym = sym_base if mt5.symbol_info(sym_base) else sym_base.replace("#", "")
        if not mt5.symbol_select(sym, True):
            return None
        info = mt5.symbol_info(sym)
        tick = mt5.symbol_info_tick(sym)
        r15 = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M15, 0, 120)
        rh1 = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_H1, 0, 80)
        if info is None or tick is None or r15 is None or rh1 is None or len(r15) < 70:
            return None

        df = pd.DataFrame(r15)
        df["ret"] = df["close"].pct_change().fillna(0.0)
        f_stat = float(df["ret"].iloc[-13:-1].var() / (df["ret"].iloc[-61:-1].var() + 1e-12))
        atr14 = float((df["high"] - df["low"]).rolling(14).mean().iloc[-2])
        atr60 = float((df["high"] - df["low"]).rolling(60).mean().iloc[-2])
        vol_rel = atr14 / max(atr60, 1e-9)

        c_arr = df["close"].iloc[-12:-1].values
        ker = float(abs(c_arr[-1] - c_arr[0]) / (np.sum(np.abs(np.diff(c_arr))) + 1e-9))
        ema20 = float(df["close"].ewm(span=20).mean().iloc[-2])
        ema50 = float(df["close"].ewm(span=50).mean().iloc[-2])
        snr = abs(ema20 - ema50) / max(atr14, 1e-9)
        dir_m15 = "BUY" if ema20 > ema50 else "SELL"

        df_h1 = pd.DataFrame(rh1)
        h1_e20 = float(df_h1["close"].ewm(span=20).mean().iloc[-2])
        h1_e50 = float(df_h1["close"].ewm(span=50).mean().iloc[-2])
        dir_h1 = "BUY" if h1_e20 > h1_e50 else "SELL"

        acc = mt5.account_info()
        lev = int(acc.leverage) if acc and acc.leverage > 0 else 100
        spec = EspecificacionActivoXM(
            simbolo=sym_base,
            precio_actual=float(tick.ask if dir_m15 == "BUY" else tick.bid),
            point=float(info.point),
            tick_value=float(info.trade_tick_value),
            contract_size=float(info.trade_contract_size),
            vol_min=float(info.volume_min),
            vol_max=float(info.volume_max),
            vol_step=float(info.volume_step),
            spread_pts=int(info.spread),
            apalancamiento=lev,
        )
        return {
            "sym_broker": sym,
            "sym_base": sym_base,
            "vela_ts": int(df["time"].iloc[-2]),
            "spec": spec,
            "direccion": dir_m15,
            "concordancia_h1": (dir_m15 == dir_h1),
            "atr14": atr14,
            "ker": ker,
            "vol_rel": vol_rel,
            "f_stat": f_stat,
            "snr": snr,
        }

    def ejecutar_ciclo_m15(self, forzar_fuera_killzone: bool = False) -> dict:
        if mt5 is None or not mt5.initialize():
            return {"status": "ERROR_MT5_NO_DISPONIBLE"}

        try:
            acc = mt5.account_info()
            eq_viva = float(acc.equity) if acc else self.estado["capital_inicial_usd"]
            margen_libre = float(acc.margin_free) if acc else eq_viva

            # Cross-Docking Automatico 2.5x
            if (not self.estado["principal_rescatado"]) and eq_viva >= self.estado["capital_inicial_usd"] * 2.5:
                self.estado["boveda_pareto_usd"] += self.estado["capital_inicial_usd"]
                self.estado["principal_rescatado"] = True
                self._guardar_estado(self.estado)

            ahora_utc = datetime.now(timezone.utc)
            en_killzone = (ahora_utc.weekday() <= 3) and (6 <= ahora_utc.hour <= 15)
            if not en_killzone and not forzar_fuera_killzone:
                return {"status": "FUERA_KILLZONE_PARETO", "hora_utc": ahora_utc.strftime("%H:%M")}

            # Evaluar los 3 activos Clase AX y aplicar despacho TOC Drum-Buffer-Rope
            candidatos_toc = []
            for sym_base in CLASE_AX_CONFIG:
                sens = self._leer_sensores_activo(sym_base)
                if sens is None:
                    continue
                sens["margen_unitario"] = sens["spec"].margen_por_lote(usar_mt5_vivo=True)
                candidatos_toc.append(sens)

            elegido = self.fabrica.apics.despachar_tambor_toc(candidatos_toc)
            if elegido is None:
                return {"status": "SIN_DATOS_CLASE_AX"}

            t_now_min = time.time() / 60.0
            base_p = self.estado["retornos_vivos_q"] if len(self.estado["retornos_vivos_q"]) >= 12 else [2.1, -1.0, 1.8, 2.9, -1.0, 2.3, 1.6, -0.8, 2.7, 1.9, -1.0, 2.4]
            dec = self.fabrica.evaluar_senal_v4(
                spec=elegido["spec"],
                direccion=elegido["direccion"],
                equidad_viva_usd=eq_viva,
                margen_libre_usd=margen_libre,
                boveda_usd=self.estado["boveda_pareto_usd"],
                principal_rescatado=self.estado["principal_rescatado"],
                atr14=elegido["atr14"],
                ker_actual=elegido["ker"],
                vol_rel_actual=elegido["vol_rel"],
                f_stat_actual=elegido["f_stat"],
                concordancia_h1=elegido["concordancia_h1"],
                t_actual_min=t_now_min,
                historial_spikes_min=self.estado["spikes_jpy_min"],
                obs_ejecucion_reciente=[float(elegido["spec"].spread_pts), 5.0, 0.45],
                retornos_base_p=base_p,
                retornos_vivos_q=self.estado["retornos_vivos_q"][-15:],
                mfe_vivos=self.estado["mfe_vivos"][-10:],
            )

            registro = {
                "modo": MODO_EJECUCION,
                "candidato_toc": elegido["sym_base"],
                "autorizada": dec.autorizada,
                "direccion": dec.direccion,
                "diagnostico": dec.diagnostico,
                "lote_total": dec.orden_mrp.lote_madre_total if dec.orden_mrp else 0.0,
                "tickets_split": dec.orden_mrp.tickets_split if dec.orden_mrp else [],
                "uso_margen": dec.orden_mrp.ratio_uso_margen if dec.orden_mrp else 0.0,
                "ssp_trades_20x": dec.trades_ssp_20x,
            }
            self._registrar_auditoria(registro)
            return registro
        finally:
            mt5.shutdown()

if __name__ == "__main__":
    print("=== CICLO UNICO RUNNER FABRICA CUANTITATIVA v4.0 ===")
    print(RunnerFabricaV4().ejecutar_ciclo_m15(forzar_fuera_killzone=True))

