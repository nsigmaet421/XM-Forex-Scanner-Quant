"""
AUDITORIA SDCA + DMAIC FASE CONTROL (CPIM / TOYOTA STANDARD WORK - v37.0)
Certifica automaticamente en vivo sobre MetaTrader 5 (MAGIC = 20262020) cuando el sistema
cumple la Regla Lean (45 dias / 10 trades o hito 2.5x con >= 6 trades) para pasar a REAL.
"""
import json
from datetime import datetime, timezone
from pathlib import Path
import MetaTrader5 as mt5
import numpy as np

MAGIC_20X = 20262020
STATE_FILE = Path(__file__).resolve().parent.parent / "logs" / "sprint_20x_state.json"

def auditar_sdca():
    if not mt5.initialize():
        print("[ANDON ROJO] MetaTrader 5 no esta abierto.")
        return
    acc = mt5.account_info()
    if acc is None:
        print("[ANDON ROJO] Sin sesion activa en MT5.")
        mt5.shutdown()
        return

    print("=" * 104)
    print(f" TABLERO SDCA & CERTIFICACION LEAN (v37.0) | Cuenta #{acc.login} | Lev 1:{acc.leverage} | Saldo: ${acc.balance:,.2f} {acc.currency}")
    print("=" * 104)

    algo_ok = bool(mt5.terminal_info().trade_allowed)
    lev_ok = (int(acc.leverage or 0) >= 500)
    print(f"  [1. STANDARD WORK] Trading Algoritmico: {'OK' if algo_ok else 'APAGADO (Activar boton)'} | Apalancamiento: 1:{acc.leverage} {'(OPTIMO)' if lev_ok else '(Subir a 1:1000 en xm.com)'}")

    deals = [d for d in (mt5.history_deals_get(datetime(2026, 1, 1, tzinfo=timezone.utc), datetime.now(timezone.utc)) or []) if d.magic == MAGIC_20X and d.entry == mt5.DEAL_ENTRY_OUT]
    n_trades = len(deals)
    if n_trades == 0:
        print("  [2. CONTROL SPC]   0 operaciones cerradas aun. Listo para arranque Lunes noche / Martes 00:00 AM Puebla.")
        print("=" * 104)
        mt5.shutdown()
        return

    primer_ts = min(int(d.time) for d in deals)
    dias_aud = max(1.0, (datetime.now(timezone.utc).timestamp() - primer_ts) / 86400.0)

    pnls = np.array([float(d.profit + d.swap + d.commission) for d in deals], dtype=float)
    ganados = pnls[pnls > 0]
    perdidos = pnls[pnls < 0]
    pf_real = float(ganados.sum() / max(1e-9, -perdidos.sum())) if len(perdidos) > 0 else 99.0
    win_rate = float((pnls >= 0).mean() * 100.0)

    max_racha, cur_racha = 0, 0
    for v in pnls:
        if v < 0:
            cur_racha += 1
            max_racha = max(max_racha, cur_racha)
        else:
            cur_racha = 0

    hito_25x = False
    if STATE_FILE.exists():
        try:
            st = json.loads(STATE_FILE.read_text(encoding="utf-8"))
            hito_25x = bool(st.get("rec_prin", False))
        except Exception:
            pass

    en_control = (max_racha <= 3) and (pf_real >= 1.80 or n_trades < 6)
    cumple_tiempo = (dias_aud >= 45.0) or (n_trades >= 10)
    cumple_adelanto = hito_25x and (n_trades >= 6)
    certificado_real = en_control and (cumple_tiempo or cumple_adelanto)

    print(f"  [2. CONTROL SPC]   Trades: {n_trades}/10 | Dias Auditados: {dias_aud:.1f}/45.0 | Win/BE: {win_rate:.1f}% | PF Real: {pf_real:.2f}")
    print(f"  [3. WESTERN ELEC.] Racha Negativa Max: {max_racha} SL (Limite <= 3) | Hito 2.5x: {'SI' if hito_25x else 'NO'} | PnL: ${pnls.sum():+,.2f} {acc.currency}")
    if certificado_real:
        print("  [4. VEREDICTO]     *** CERTIFICADO PARA REAL *** Regla Lean cumplida bajo control SPC. Cambiar MODO_PERMITIDO = 'REAL'.")
    elif en_control:
        print(f"  [4. VEREDICTO]     VERDE (EN AUDITORIA SDCA) - Faltan {max(0.0, 45.0 - dias_aud):.1f} dias o {max(0, 10 - n_trades)} trades (o hito 2.5x con >=6 trades).")
    else:
        print("  [4. VEREDICTO]     ROJO (ANDON) - Desviacion estadistica detectada. Detener y auditar causa raiz Ishikawa.")
    print("=" * 104)
    mt5.shutdown()

if __name__ == "__main__":
    auditar_sdca()
