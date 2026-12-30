import sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from estudio_probabilidad_grafica.simulacion_7_activos_v66 import extraer_senales_portafolio, simular_portafolio_completo

if __name__ == "__main__":
    canales = extraer_senales_portafolio()
    # Filtrar solo los 5 activos con PF > 1.00 validados en RAM
    top5 = {k: v for k, v in canales.items() if any(k.startswith(s) for s in ("GOLD_", "CADJPY_", "EURJPY_", "CHFJPY_", "GBPJPY_"))}
    r = simular_portafolio_completo(top5, "V2_ModB_Hibrido_Acotado")

    print("=" * 98)
    print(" PORTAFOLIO DEPURADO TOP 5 ACTIVOS GANADORES (V2_ModB_Hibrido_Acotado | N=10,000 MONTE CARLO)")
    print("=" * 98)
    print(f"  Trades totales:      {r['trades']}")
    print(f"  Win Rate:            {r['wr']:.1f}%")
    print(f"  Profit Factor:       {r['pf']:.2f}")
    print(f"  Expectancy:          {r['exp_r']:+.3f}R por operacion")
    print(f"  Suma Neta:           {r['suma_r']:+.1f}R")
    print(f"  Supervivencia MC:    {r['surv_pct']:.1f}%")
    print(f"  Prob. Meta 20x:      {r['meta_20x_pct']:.1f}% | Mediana: {r['med_d']:.1f} dias (P25={r['p25_d']:.1f}d / P75={r['p75_d']:.1f}d)")
    print("=" * 98)
