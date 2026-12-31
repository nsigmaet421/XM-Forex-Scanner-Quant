import sys
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from estudio_probabilidad_grafica.prueba_capa_ab_gen4_ram import ACTIVOS_GEN4, construir_features_ab
from estudio_probabilidad_grafica.prueba_capa_c_kelly_boveda_ram import extraer_trades_capa_a
from xm_forex.kelly import kelly_bayesian

def main() -> None:
    dfs = [extraer_trades_capa_a(construir_features_ab(pd.read_parquet(p)), s, sp, sl) for s, (p, sp, sl) in ACTIVOS_GEN4.items()]
    ev = pd.concat(dfs, ignore_index=True).sort_values("dt").reset_index(drop=True)

    cart, bov, wins, losses, rneg, max_rneg = 3000.0, 0.0, 0, 0, 0, 0
    pico, max_dd = 3000.0, 0.0
    por_trim = {}

    for _, row in ev.iterrows():
        q = str(row["dt"].to_period("Q"))
        if q not in por_trim:
            por_trim[q] = {"t": 0, "w": 0, "l": 0, "cart": cart, "bov": bov}
        kb = float(kelly_bayesian(12.0, 9.0, wins + 12, losses + 9, payoff_ratio=1.30, kelly_fraction=0.45))
        rk = float(np.clip(kb if bov < 3000.0 else kb * 1.25, 0.06, 0.11))
        pnl = cart * rk * float(row["pnl_r"])
        cart = max(0.0, cart + pnl)
        por_trim[q]["t"] += 1
        if pnl > 0:
            wins += 1
            por_trim[q]["w"] += 1
            rneg = 0
        else:
            losses += 1
            por_trim[q]["l"] += 1
            rneg += 1
            max_rneg = max(max_rneg, rneg)
        while cart >= 6000.0:
            bov += 3000.0
            cart -= 3000.0
        pat = cart + bov
        pico = max(pico, pat)
        max_dd = max(max_dd, (pico - pat) / pico)
        por_trim[q]["cart"] = cart
        por_trim[q]["bov"] = bov

    print("=" * 98)
    print(" WALK-FORWARD REAL M15 XM (USDJPY + BTCUSD | GEN-4 v2.0 | INICIO $3,000 MXN + BOVEDA $3,000)")
    print("=" * 98)
    print(f"  * Total Trades M15: {wins + losses} | Ganados: {wins} ({wins/(wins+losses)*100:.1f}%) | Perdidos: {losses} ({losses/(wins+losses)*100:.1f}%)")
    print(f"  * Racha Max Perdidas: {max_rneg} seguidas | Drawdown Max Patrimonio: {max_dd*100:.1f}%")
    print(f"  * SALDO FINAL: Cartucho = ${cart:,.2f} + Retirado en Banco = ${bov:,.2f} -> TOTAL = ${cart + bov:,.2f} MXN")
    print("-" * 98)
    print("  Trimestre | Trades | Ganados | Perdidos | WinRate | Saldo Cartucho | Retirado Banco | Patrimonio Total")
    print("-" * 98)
    for q, d in por_trim.items():
        wr_q = d["w"] / max(1, d["t"]) * 100.0
        tot_q = d["cart"] + d["bov"]
        print(f"  {q:9s} | {d['t']:6d} | {d['w']:7d} | {d['l']:8d} | {wr_q:6.1f}% | "
              f"${d['cart']:13,.2f} | ${d['bov']:13,.2f} | ${tot_q:15,.2f}")
    print("=" * 98)

if __name__ == "__main__":
    main()
