from datetime import datetime, timedelta, timezone
import numpy as np
import pandas as pd
import MetaTrader5 as mt5

def main() -> None:
    if not mt5.initialize():
        print("[ERROR] Abre MetaTrader 5 antes de ejecutar la auditoria.")
        return

    acc = mt5.account_info()
    if not acc:
        print("[ERROR] No se pudo obtener informacion de la cuenta.")
        mt5.shutdown()
        return

    ahora_pue = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print("=" * 104)
    print(f" AUDITORIA POST-MORTEM & ESTADO EN VIVO | Cuenta #{acc.login} ({acc.currency})")
    print(f" Balance: ${acc.balance:,.2f} | Equidad: ${acc.equity:,.2f} | Flotante: ${acc.profit:+,.2f} | {ahora_pue} Puebla")
    print("=" * 104)

    # 1. ESTADO EN VIVO (ORDENES PENDIENTES Y POSICIONES ABIERTAS)
    ordenes = mt5.orders_get() or []
    posiciones = mt5.positions_get() or []

    print("\n[1. RADAR EN VIVO (ORDENES Y POSICIONES)]")
    if not ordenes and not posiciones:
        print("  * Sin ordenes pendientes ni posiciones abiertas actualmente.")
    for o in ordenes:
        tk = mt5.symbol_info_tick(o.symbol)
        px_act = tk.ask if o.type in (mt5.ORDER_TYPE_BUY_LIMIT, mt5.ORDER_TYPE_BUY_STOP) else tk.bid
        dist = px_act - o.price_open
        exp_str = datetime.fromtimestamp(o.time_expiration).strftime("%H:%M:%S") if o.time_expiration > 0 else "GTC"
        print(f"  * [PENDIENTE] #{o.ticket} {o.symbol} | Vol={o.volume_current} | Entrada={o.price_open:.2f} | Actual={px_act:.2f} (Dist={dist:+.2f}) | SL={o.sl:.2f} | TP={o.tp:.2f} | Exp={exp_str} | Tag={o.comment}")

    for p in posiciones:
        tk = mt5.symbol_info_tick(p.symbol)
        tipo = "BUY" if p.type == mt5.POSITION_TYPE_BUY else "SELL"
        px_act = tk.bid if tipo == "BUY" else tk.ask
        print(f"  * [ABIERTA]   #{p.ticket} {p.symbol} ({tipo}) | Vol={p.volume} | Entrada={p.price_open:.2f} | Actual={px_act:.2f} | SL={p.sl:.2f} | TP={p.tp:.2f} | PnL=${p.profit:+,.2f} | Tag={p.comment}")

    # 2. AUDITORIA DE HISTORIAL CERRADO (ULTIMOS 30 DIAS)
    desde = datetime.now(timezone.utc) - timedelta(days=30)
    hasta = datetime.now(timezone.utc) + timedelta(days=1)
    deals = mt5.history_deals_get(desde, hasta) or []

    cierres = []
    for d in deals:
        # Filtrar solo cierres reales de operaciones (DEAL_ENTRY_OUT o INOUT) y excluir depositos/balance
        if d.type in (mt5.DEAL_TYPE_BUY, mt5.DEAL_TYPE_SELL) and d.entry in (mt5.DEAL_ENTRY_OUT, mt5.DEAL_ENTRY_INOUT):
            pnl_neto = float(d.profit + d.commission + d.swap)
            dt_local = datetime.fromtimestamp(d.time)
            cierres.append({
                "ticket": d.order,
                "symbol": d.symbol,
                "hora_pue": dt_local.hour,
                "fecha": dt_local.strftime("%Y-%m-%d %H:%M"),
                "vol": d.volume,
                "precio": d.price,
                "pnl": pnl_neto,
                "tag": d.comment,
            })

    print("\n[2. METRICAS ESTADISTICAS (HISTORIAL CERRADO 30 DIAS)]")
    if not cierres:
        print("  * Aun no hay operaciones cerradas en los ultimos 30 dias.")
        print("=" * 104)
        mt5.shutdown()
        return

    df = pd.DataFrame(cierres)
    total = len(df)
    ganadoras = df[df["pnl"] > 0]
    perdedoras = df[df["pnl"] < 0]

    n_win = len(ganadoras)
    n_loss = len(perdedoras)
    win_rate = (n_win / total) * 100.0 if total > 0 else 0.0

    gross_profit = float(ganadoras["pnl"].sum()) if n_win > 0 else 0.0
    gross_loss = abs(float(perdedoras["pnl"].sum())) if n_loss > 0 else 0.0
    net_profit = float(df["pnl"].sum())

    profit_factor = (gross_profit / gross_loss) if gross_loss > 0 else (99.9 if gross_profit > 0 else 0.0)
    avg_win = float(ganadoras["pnl"].mean()) if n_win > 0 else 0.0
    avg_loss = abs(float(perdedoras["pnl"].mean())) if n_loss > 0 else 0.0
    payoff_ratio = (avg_win / avg_loss) if avg_loss > 0 else (99.9 if avg_win > 0 else 0.0)
    esperanza = net_profit / total

    # Drawdown maximo sobre curva de PnL cerrado
    curva = df["pnl"].cumsum()
    pico = curva.cummax()
    max_dd = float((pico - curva).max())

    print(f"  * Operaciones Totales : {total} (Ganadas: {n_win} | Perdidas: {n_loss})")
    print(f"  * Win Rate (Acierto)  : {win_rate:.1f}%")
    print(f"  * Profit Factor (PF)  : {profit_factor:.2f}  (Objetivo institucional > 1.50)")
    print(f"  * Payoff Ratio (R:R)  : {payoff_ratio:.2f}  (Ganancia media ${avg_win:.2f} vs Perdida media -${avg_loss:.2f})")
    print(f"  * Esperanza Matematica: ${esperanza:+.2f} {acc.currency} por operacion")
    print(f"  * PnL Neto Acumulado  : ${net_profit:+,.2f} {acc.currency} | Max Drawdown Cerrado: -${max_dd:,.2f} {acc.currency}")

    print("\n[3. DESGLOSE POR ACTIVO]")
    res_sym = df.groupby("symbol").agg(
        Trades=("pnl", "count"),
        WinRate=("pnl", lambda s: round((s > 0).mean() * 100, 1)),
        PnL_Neto=("pnl", lambda s: round(s.sum(), 2))
    )
    print(res_sym.to_string())

    print("\n[4. ULTIMAS 10 OPERACIONES CERRADAS]")
    ult = df.tail(10)[["fecha", "ticket", "symbol", "vol", "precio", "pnl", "tag"]]
    print(ult.to_string(index=False))
    print("=" * 104)

    mt5.shutdown()

if __name__ == "__main__":
    main()
