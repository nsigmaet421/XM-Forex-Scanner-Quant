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
    margen_libre = float(acc.margin_free) if acc else saldo_actual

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
    cierres = [d for d in deals if d.magic == MAGIC_20X and d.entry == mt5.DEAL_ENTRY_OUT]
    cierres.sort(key=lambda x: x.time)

    pnls = np.array([float(d.profit + d.swap + d.commission) for d in cierres], dtype=float)
    n_trades = len(pnls)

    # Stock de Seguridad (SS) de margen libre (Politica s, S)
    ss_pct = (margen_libre / max(1e-9, equidad_actual)) * 100.0

    print("=" * 112)
    print(f" TABLERO EJECUTIVO SCOR / LEAN / SIX SIGMA (SDCA - v52.0) | INICIO: {fecha_inicio_str} | HOY: {ahora.strftime('%Y-%m-%d %H:%M UTC')}")
    print("=" * 112)
    print(f"  Cuenta XM: {acc.login if acc else 'N/A'} ({'DEMO' if (acc and acc.trade_mode == mt5.ACCOUNT_TRADE_MODE_DEMO) else 'REAL'}) | Saldo: ${saldo_actual:,.2f} MXN | Equidad: ${equidad_actual:,.2f} MXN | Stock Seguridad Margen: {ss_pct:.1f}%")

    if n_trades == 0:
        print("  [ESTADO] 0 trades cerrados bajo magic=16022026. Sistema congelado en v52.0 esperando Killzone (Mar-Jue + Vie Elite).")
        mt5.shutdown()
        return

    ganancias = pnls[pnls > 0].sum()
    perdidas = -pnls[pnls < 0].sum()
    pf_real = float(ganancias / max(1e-9, perdidas))
    win_rate = float(np.mean(pnls > 0)) * 100.0
    neto_mxn = float(pnls.sum())

    # 1. Cartas SPC: I-MR, EWMA (lambda=0.20) y CUSUM tabular
    media_pnl = float(np.mean(pnls))
    mr = np.abs(np.diff(pnls)) if n_trades > 1 else np.array([0.0])
    mr_bar = float(np.mean(mr))
    sigma_est = max(1.0, mr_bar / 1.128)
    ucl, lcl = media_pnl + 3.0 * sigma_est, media_pnl - 3.0 * sigma_est

    ewma = media_pnl
    for x in pnls:
        ewma = 0.20 * x + 0.80 * ewma

    cusum_pos, cusum_neg = 0.0, 0.0
    for x in pnls:
        z = (x - media_pnl) / sigma_est
        cusum_pos = max(0.0, cusum_pos + z - 0.5)
        cusum_neg = max(0.0, cusum_neg - z - 0.5)

    # 2. Racha negativa maxima (Western Electric)
    racha_neg, max_racha_neg = 0, 0
    for p in pnls:
        if p < 0:
            racha_neg += 1
            max_racha_neg = max(max_racha_neg, racha_neg)
        else:
            racha_neg = 0

    # 3. OEE (Disponibilidad x Rendimiento x Calidad) y SCOR (POF + Cash-to-Cash)
    dias_transcurridos = max(1.0, (ahora - fecha_inicio).total_seconds() / 86400.0)
    trades_esperados = max(0.5, (dias_transcurridos / 30.0) * 5.1)
    disponibilidad = 1.00
    rendimiento = min(1.20, n_trades / trades_esperados)
    calidad = min(1.20, pf_real / 4.38) if perdidas > 0 else 1.20
    oee = disponibilidad * rendimiento * calidad * 100.0

    # Cash-to-Cash Cycle Time (dias hasta rescate de principal 2.5x = $7,500 MXN)
    c2c_status = "COMPLETADO (Riesgo Propio = $0.00)" if (saldo_actual >= 7500.0 or estado.get("principal_rescatado", False)) else f"EN CURSO ({dias_transcurridos:.1f} dias | Meta Mediana: 36 dias)"

    print("-" * 112)
    print(f"  1. METRICAS DE DESEMPENO ({n_trades} trades cerrados):")
    print(f"     - PnL Neto Acumulado : ${neto_mxn:+,.2f} MXN | Win Rate: {win_rate:5.1f}% | Profit Factor Real: {pf_real:.2f} (Meta >= 1.50)")
    print(f"     - Racha Negativa Max : {max_racha_neg} seguidos (Alerta Western Electric >= 4)")
    print(f"  2. CONTROL ESTADISTICO DE PROCESOS (SPC: I-MR + EWMA + CUSUM):")
    print(f"     - Media I-MR         : ${media_pnl:+,.2f} MXN | Limites 3-Sigma: [${lcl:+,.2f}, ${ucl:+,.2f}]")
    print(f"     - EWMA (lambda=0.20) : ${ewma:+,.2f} MXN | CUSUM (+ / -): {cusum_pos:.2f} / {cusum_neg:.2f} (Umbral H = 4.00)")
    print(f"  3. INDICADORES INDUSTRIALES & LOGISTICA (OEE & SCOR):")
    print(f"     - OEE Global         : {oee:5.1f}% (Disp: {disponibilidad*100:.0f}% x Rend: {rendimiento*100:.0f}% x Cal: {calidad*100:.0f}%)")
    print(f"     - SCOR Cash-to-Cash  : {c2c_status}")
    print("-" * 112)

    if max_racha_neg >= 4 or cusum_neg >= 4.0 or saldo_actual < 1350.0:
        veredicto = "[JIDOKA - DETENER LINEA] Desviacion fuera de control estadistico (CUSUM/Western Electric). Revisar causa raiz."
    elif saldo_actual >= 7500.0 and n_trades >= 6:
        veredicto = "[APROBADO TEMPRANO - ANSI/ASQ Z1.4] Hito 2.5x ($7,500 MXN) alcanzado con >= 6 trades. Listo para Real ($3,000 MXN)."
    elif n_trades >= 10 and pf_real >= 1.50 and neto_mxn > 0:
        veredicto = "[APROBADO ESTANDAR - ANSI/ASQ Z1.4] Lote >= 10 trades con PF >= 1.50. Listo para Real ($3,000 MXN)."
    else:
        faltan = max(0, 10 - n_trades)
        veredicto = f"[EN AUDITORIA SDCA] Proceso dentro de banda Six Sigma. Faltan ~{faltan} trades (o llegar a $7,500 MXN con >= 6 trades)."

    print(f"  DICTAMEN FINAL: {veredicto}")
    print("=" * 112)
    mt5.shutdown()

if __name__ == "__main__":
    ejecutar_auditoria_sdca()
