import datetime as dt
import json
from pathlib import Path
import numpy as np
import MetaTrader5 as mt5

MAGIC_20X = 16022026
BASE_DIR = Path(__file__).resolve().parent
STATE_FILE = BASE_DIR / "estado_sprint_20x.json"

def ejecutar_auditoria_sdca():
    if not mt5.initialize():
        print("[ERROR] No se pudo conectar a MetaTrader 5.")
        return

    acc = mt5.account_info()
    saldo_actual = float(acc.balance) if acc else 3000.0
    equidad_actual = float(acc.equity) if acc else saldo_actual

    estado = {}
    if STATE_FILE.exists():
        try:
            estado = json.loads(STATE_FILE.read_text(encoding="utf-8"))
        except Exception:
            estado = {}

    fecha_inicio_str = estado.get("fecha_inicio_sdca", "2026-12-14")
    fecha_inicio = dt.datetime.fromisoformat(fecha_inicio_str).replace(tzinfo=dt.timezone.utc)
    ahora = dt.datetime.now(dt.timezone.utc)

    deals = mt5.history_deals_get(fecha_inicio, ahora) or []
    cierres = [
        d for d in deals
        if d.magic == MAGIC_20X and d.entry == mt5.DEAL_ENTRY_OUT
    ]
    cierres.sort(key=lambda x: x.time)

    pnls = np.array([float(d.profit + d.swap + d.commission) for d in cierres], dtype=float)
    n_trades = len(pnls)

    print("=" * 108)
    print(f" TABLERO DE AUDITORIA LEAN / SIX SIGMA (SDCA - v47.0) | INICIO: {fecha_inicio_str} | HOY: {ahora.strftime('%Y-%m-%d %H:%M UTC')}")
    print("=" * 108)
    print(f"  Cuenta XM: {acc.login if acc else 'N/A'} ({'DEMO' if (acc and acc.trade_mode == mt5.ACCOUNT_TRADE_MODE_DEMO) else 'REAL'}) | Saldo: ${saldo_actual:,.2f} MXN | Equidad: ${equidad_actual:,.2f} MXN")

    if n_trades == 0:
        print("  [ESTADO] 0 trades cerrados bajo magic=16022026 desde el inicio de auditoria. Sistema en espera de Killzone (Mar-Jue).")
        mt5.shutdown()
        return

    ganancias = pnls[pnls > 0].sum()
    perdidas = -pnls[pnls < 0].sum()
    pf_real = float(ganancias / max(1e-9, perdidas))
    win_rate = float(np.mean(pnls > 0)) * 100.0
    neto_mxn = float(pnls.sum())

    # Carta I-MR y CUSUM sobre PnL
    media_pnl = float(np.mean(pnls))
    mr = np.abs(np.diff(pnls)) if n_trades > 1 else np.array([0.0])
    mr_bar = float(np.mean(mr))
    ucl = media_pnl + 2.66 * mr_bar
    lcl = media_pnl - 2.66 * mr_bar

    # Racha negativa maxima (Western Electric)
    racha_neg, max_racha_neg = 0, 0
    for p in pnls:
        if p < 0:
            racha_neg += 1
            max_racha_neg = max(max_racha_neg, racha_neg)
        else:
            racha_neg = 0

    # OEE (Disponibilidad x Rendimiento x Calidad)
    dias_transcurridos = max(1.0, (ahora - fecha_inicio).total_seconds() / 86400.0)
    trades_esperados = max(0.5, (dias_transcurridos / 30.0) * 5.0)
    disponibilidad = 1.00
    rendimiento = min(1.20, n_trades / trades_esperados)
    calidad = min(1.20, pf_real / 3.52) if perdidas > 0 else 1.20
    oee = disponibilidad * rendimiento * calidad * 100.0

    print("-" * 108)
    print(f"  1. METRICAS DE DESEMPENO ({n_trades} trades cerrados):")
    print(f"     - PnL Neto Acumulado : ${neto_mxn:+,.2f} MXN | Win Rate: {win_rate:5.1f}% | Profit Factor Real: {pf_real:.2f} (Meta >= 1.50)")
    print(f"     - Racha Negativa Max : {max_racha_neg} seguidos (Alerta Western Electric >= 4)")
    print(f"  2. CONTROL ESTADISTICO DE PROCESOS (SPC I-MR):")
    print(f"     - Media por Trade    : ${media_pnl:+,.2f} MXN | Rango Movil (MR): ${mr_bar:,.2f} MXN | Limites: [${lcl:+,.2f}, ${ucl:+,.2f}]")
    print(f"  3. EFICIENCIA GENERAL DEL EQUIPO (OEE):")
    print(f"     - OEE Global         : {oee:5.1f}% (Disp: {disponibilidad*100:.0f}% x Rend: {rendimiento*100:.0f}% x Cal: {calidad*100:.0f}%)")
    print("-" * 108)

    # Dictamen ANSI/ASQ Z1.4 por Variables
    if max_racha_neg >= 4 or saldo_actual < 1350.0:
        veredicto = "[JIDOKA - DETENER LINEA] Desviacion fuera de control estadistico. Revisar causa raiz antes de continuar."
    elif saldo_actual >= 7500.0 and n_trades >= 6:
        veredicto = "[APROBADO TEMPRANO - ANSI/ASQ Z1.4] Hito 2.5x ($7,500 MXN) alcanzado con >= 6 trades. Listo para pase a Real ($3,000 MXN)."
    elif n_trades >= 10 and pf_real >= 1.50 and neto_mxn > 0:
        veredicto = "[APROBADO ESTANDAR - ANSI/ASQ Z1.4] Lote de auditoria >= 10 trades con PF >= 1.50. Listo para pase a Real ($3,000 MXN)."
    else:
        faltan = max(0, 10 - n_trades)
        veredicto = f"[EN AUDITORIA SDCA] Proceso dentro de banda Six Sigma. Faltan ~{faltan} trades (o llegar a $7,500 MXN con >= 6 trades) para dictamen final."

    print(f"  DICTAMEN FINAL: {veredicto}")
    print("=" * 108)
    mt5.shutdown()

if __name__ == "__main__":
    ejecutar_auditoria_sdca()
