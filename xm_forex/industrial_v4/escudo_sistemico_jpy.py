"""
LADRILLO 9 (PRODUCCION REAL): ESCUDO SISTEMICO JPY (SVD CANASTA + BNS JUMPS + MARCHENKO-PASTUR)
-----------------------------------------------------------------------------------------------
Tres sensores fisicos ortogonales de alta precision para pares JPY en M15:
  1. Fuerza Relativa Ortogonal del Yen (Cesta 5 pares JPY + SVD primer componente).
  2. Deteccion de Saltos Barndorff-Nielsen & Shephard (Bipower Variation J_t / RV_t).
  3. Correlacion Espectral de Marchenko-Pastur (lambda_max vs lambda_+).
"""
from dataclasses import dataclass
import math
from typing import Dict, List, Optional
import numpy as np

CANASTA_JPY = ("USDJPY#", "EURJPY#", "GBPJPY#", "CADJPY#", "CHFJPY#")

@dataclass
class DiagnosticoEscudoJPY:
    simbolo: str
    direccion: str
    flujo_yen_confirmado: bool
    consenso_cesta_jpy: float
    ratio_salto_bns: float
    salto_detectado: bool
    lambda_max_mp: float
    umbral_ruido_mp: float
    factor_concentracion_mp: float
    autorizado: bool
    motivo: str

class EscudoSistemicoJPY:
    """Sensor multivariado de flujo ortogonal, saltos discretos y colapso espectral."""

    def __init__(self, umbral_salto_bns: float = 0.42, consenso_min_cesta: float = 0.60):
        self.umbral_salto = umbral_salto_bns
        self.consenso_min = consenso_min_cesta

    def analizar_saltos_bns(self, retornos_m15: np.ndarray) -> tuple[float, bool]:
        """
        Barndorff-Nielsen & Shephard (2004):
          RV = sum(r_i^2)
          BV = (pi / 2) * sum(|r_i| * |r_{i-1}|)
          J_ratio = max(0, RV - BV) / RV
        """
        r = np.asarray(retornos_m15, dtype=float)
        if len(r) < 8:
            return 0.0, False
        rv = float(np.sum(r ** 2))
        if rv <= 1e-14:
            return 0.0, False
        bv = (math.pi / 2.0) * float(np.sum(np.abs(r[1:]) * np.abs(r[:-1])))
        j_ratio = max(0.0, rv - bv) / rv
        return round(j_ratio, 4), bool(j_ratio > self.umbral_salto)

    def analizar_marchenko_pastur(self, matriz_retornos: np.ndarray) -> tuple[float, float, float]:
        """
        Calcula lambda_max de la matriz de correlacion de N activos en T barras
        y lo compara con el borde superior de ruido aleatorio lambda_+ = (1 + sqrt(N/T))^2.
        """
        X = np.asarray(matriz_retornos, dtype=float)
        if X.ndim != 2 or X.shape[0] < 2 or X.shape[1] < 10:
            return 1.0, 2.0, 1.0
        N, T = X.shape
        stds = np.std(X, axis=1)
        if np.any(stds <= 1e-12):
            return 1.0, 2.0, 1.0
        corr = np.corrcoef(X)
        eigvals = np.linalg.eigvalsh(corr)
        lam_max = float(np.max(eigvals))
        lam_plus = (1.0 + math.sqrt(N / float(T))) ** 2

        # Si lambda_max supera el ruido aleatorio y absorbe >75% de la varianza total (N)
        ratio_absorcion = lam_max / float(N)
        if lam_max > lam_plus and ratio_absorcion > 0.82:
            factor = 0.65  # Amortiguacion por colapso de correlacion hacia 1 factor unico
        elif lam_max > lam_plus and ratio_absorcion > 0.70:
            factor = 0.80
        else:
            factor = 1.00
        return round(lam_max, 4), round(lam_plus, 4), factor

    def analizar_flujo_ortogonal_jpy(
        self,
        direccion_objetivo: str,
        retornos_cesta: Dict[str, np.ndarray],
        ventana: int = 8,
    ) -> tuple[bool, float]:
        """
        En pares XXX/JPY, una subida (+retorno) implica debilidad del Yen (JPY vende),
        y una caida (-retorno) implica fortaleza del Yen (JPY compra).
        Verifica que al menos consenso_min de los pares disponibles de la cesta
        confirmen el mismo movimiento direccional neto del Yen.
        """
        signo_obj = 1.0 if direccion_objetivo.upper() == "BUY" else -1.0
        votos = []
        series_validas = []
        for sym, arr in retornos_cesta.items():
            r = np.asarray(arr, dtype=float)
            if len(r) >= ventana:
                seg = r[-ventana:]
                series_validas.append(seg)
                impulso = float(np.sum(seg))
                votos.append(1.0 if (impulso * signo_obj) > 0 else 0.0)

        if len(votos) < 3:
            return True, 1.0

        consenso = float(np.mean(votos))
        # Si hay >=3 series, verificamos que el primer modo SVD concentre flujo direccional
        if len(series_validas) >= 3:
            M = np.vstack(series_validas)
            _, s_vals, _ = np.linalg.svd(M, full_matrices=False)
            energia_modo1 = float((s_vals[0] ** 2) / max(float(np.sum(s_vals ** 2)), 1e-12))
            if energia_modo1 < 0.45 and consenso < 0.75:
                return False, round(consenso, 3)

        return bool(consenso >= self.consenso_min), round(consenso, 3)

    def auditar_escudo(
        self,
        simbolo: str,
        direccion: str,
        retornos_activo_m15: np.ndarray,
        retornos_cesta_jpy: Dict[str, np.ndarray],
    ) -> DiagnosticoEscudoJPY:
        j_ratio, hay_salto = self.analizar_saltos_bns(retornos_activo_m15[-16:])
        if hay_salto:
            return DiagnosticoEscudoJPY(
                simbolo, direccion, False, 0.0, j_ratio, True, 0.0, 0.0, 0.0,
                False, f"BNS_JUMP_SPIKE: J/RV={j_ratio:.2f} > {self.umbral_salto}"
            )

        flujo_ok, consenso = self.analizar_flujo_ortogonal_jpy(direccion, retornos_cesta_jpy, ventana=8)
        if not flujo_ok:
            return DiagnosticoEscudoJPY(
                simbolo, direccion, False, consenso, j_ratio, False, 0.0, 0.0, 0.0,
                False, f"SVD_FLUJO_JPY_DEBIL: Consenso={consenso*100:.0f}% < {self.consenso_min*100:.0f}%"
            )

        # Construir matriz para Marchenko-Pastur con los pares disponibles de longitud >= 24
        filas = [np.asarray(v[-24:], dtype=float) for v in retornos_cesta_jpy.values() if len(v) >= 24]
        if len(filas) >= 3:
            lam_max, lam_plus, factor_mp = self.analizar_marchenko_pastur(np.vstack(filas))
        else:
            lam_max, lam_plus, factor_mp = 1.0, 2.0, 1.0

        return DiagnosticoEscudoJPY(
            simbolo=simbolo,
            direccion=direccion,
            flujo_yen_confirmado=True,
            consenso_cesta_jpy=consenso,
            ratio_salto_bns=j_ratio,
            salto_detectado=False,
            lambda_max_mp=lam_max,
            umbral_ruido_mp=lam_plus,
            factor_concentracion_mp=factor_mp,
            autorizado=True,
            motivo=f"ESCUDO_OK (SVD={consenso*100:.0f}% | J/RV={j_ratio:.2f} | MP_Factor={factor_mp})",
        )
