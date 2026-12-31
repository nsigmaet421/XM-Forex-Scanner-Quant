import sys
import time
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from estudio_probabilidad_grafica.prueba_capa_ab_gen4_ram import ACTIVOS_GEN4, construir_features_ab
from estudio_probabilidad_grafica.prueba_capa_c_kelly_boveda_ram import extraer_trades_capa_a

def calcular_ruina_exacta() -> None:
    t0 = time.perf_counter()
    dfs = [extraer_trades_capa_a(construir_features_ab(pd.read_parquet(p)), s, sp, sl) for s, (p, sp, sl) in ACTIVOS_GEN4.items()]
    ev = pd.concat(dfs, ignore_index=True).sort_values("dt").reset_index(drop=True)
    r_arr = ev["pnl_r"].values

    wins = r_arr[r_arr > 0]
    losses = r_arr[r_arr <= 0]
    p = len(wins) / len(r_arr)
    q = 1.0 - p
    avg_win = float(np.mean(wins))
    avg_loss = float(abs(np.mean(losses)))
    b = avg_win / max(avg_loss, 1e-9)

    edge = (p * b - q) / b
    ror_analitico = ((1.0 - edge) / (1.0 + edge)) ** 12.0 * 100.0 if edge > 0 else 100.0

    # Vectorizado en NumPy: N = 20,000 trayectorias x 350 trades (< 0.15 segundos)
    rng = np.random.default_rng(123)
    n_sims = 20_000
    shocks = rng.choice(r_arr, size=(n_sims, 350), replace=True)

    cart = np.full(n_sims, 3000.0, dtype=float)
    bov = np.zeros(n_sims, dtype=float)
    toco_50 = np.zeros(n_sims, dtype=bool)
    ruina_tot = np.zeros(n_sims, dtype=bool)

    for step in range(350):
        rk = np.where(bov < 3000.0, 0.08, 0.10)
        vivos = ~ruina_tot
        cart[vivos] = np.maximum(0.0, cart[vivos] * (1.0 + rk[vivos] * shocks[vivos, step]))

        retirar = vivos & (cart >= 6000.0)
        bov[retirar] += 3000.0
        cart[retirar] -= 3000.0

        eq = cart + bov
        toco_50 |= (eq < 1500.0)
        ruina_tot |= (eq < 500.0)

    print("=" * 98)
    print(" ANALISIS DE RIESGO DE RUINA (RISK OF ROR) — SISTEMA GEN-4 v2.0 (N = 20,000 SIMULACIONES)")
    print("=" * 98)
    print(f"  * Parametros Empiricos M15:  WinRate = {p*100:.1f}% | Ganancia Media = +{avg_win:.2f}R | Perdida Media = -{avg_loss:.2f}R | Ratio = {b:.2f}")
    print(f"  * Ventaja Estadistica (Edge):+{edge*100:.2f}% por unidad de riesgo")
    print("-" * 98)
    print(f"  1. Ruina Analitica Teorica (Balsara, 12 unidades):   {ror_analitico:5.2f}%")
    print(f"  2. Ruina Tecnica en Monte Carlo (< $500 MXN):        {np.mean(ruina_tot)*100:5.2f}%  (Supervivencia = {(1-np.mean(ruina_tot))*100:.2f}%)")
    print(f"  3. Drawdown Critico (-50% / < $1,500 MXN):           {np.mean(toco_50)*100:5.2f}%")
    print(f"  4. Riesgo de Perdida Neta de Capital (< $3,000 MXN): {np.mean((cart+bov)<3000.0)*100:5.2f}%")
    print(f"  5. Probabilidad de Rescate Boveda ($3,000 al Banco): {np.mean(bov>=3000.0)*100:5.2f}%")
    print("=" * 98)
    print(f"[TIEMPO DE CALCULO EN RAM]: {(time.perf_counter() - t0):.2f} segundos")

if __name__ == "__main__":
    calcular_ruina_exacta()
