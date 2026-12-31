from datetime import datetime, timedelta, timezone
import MetaTrader5 as mt5

def resolver_simbolo(sym_pref: str) -> str | None:
    for s in (sym_pref, sym_pref.upper(), sym_pref.upper() + "#"):
        if mt5.symbol_info(s) is not None:
            mt5.symbol_select(s, True)
            return s
    return None

def obtener_filling_mode(info) -> int:
    fm = info.filling_mode
    if fm & 1:
        return mt5.ORDER_FILLING_FOK
    if fm & 2:
        return mt5.ORDER_FILLING_IOC
    return mt5.ORDER_FILLING_RETURN

def main() -> None:
    if not mt5.initialize():
        print("[ERROR] No se pudo conectar a MetaTrader 5. Verifica que este abierto.")
        return

    acc = mt5.account_info()
    if not acc or acc.trade_mode != mt5.ACCOUNT_TRADE_MODE_DEMO:
        print("[BLOQUEO DE SEGURIDAD] Este ejecutor SOLO funciona en cuentas DEMO.")
        mt5.shutdown()
        return

    sym = resolver_simbolo("BTCUSD#")
    if not sym:
        print("[ERROR] No se encontro BTCUSD# en XM.")
        mt5.shutdown()
        return

    info = mt5.symbol_info(sym)
    tk = mt5.symbol_info_tick(sym)
    dig = info.digits

    # Parametros exactos del Plan de Operacion #1 (Laboratorio Demo)
    precio_entrada = round(49920.00, dig)
    sl = round(49385.40, dig)
    tp = round(50989.20, dig)  # TP2 final (TP1 en 50454.60 lo gestionamos con parcial)
    lote = 0.03
    expiracion = datetime.now(timezone.utc) + timedelta(hours=4)

    print("=" * 90)
    print(f" EJECUTOR DEMO SEGURO | Cuenta #{acc.login} ({acc.currency}) | Balance: ${acc.balance:,.2f}")
    print(f" Mercado Actual {sym}: Bid={tk.bid:.{dig}f} | Ask={tk.ask:.{dig}f}")
    print("-" * 90)
    print(f" ORDEN A ENVIAR : BUY LIMIT (Pendiente)")
    print(f" Volumen        : {lote} lotes (Riesgo estimado: ~$16.04 USD / 1.79%)")
    print(f" Precio Entrada : {precio_entrada:.{dig}f}")
    print(f" Stop Loss (SL) : {sl:.{dig}f}")
    print(f" Take Profit    : {tp:.{dig}f} (Vigilaremos TP1 parcial en 50,454.60)")
    print(f" Expiracion     : 4 horas ({expiracion.strftime('%H:%M UTC')})")
    print("=" * 90)

    if tk.ask <= precio_entrada:
        print(f"[AVISO] El precio actual ({tk.ask:.{dig}f}) ya bajo de {precio_entrada:.{dig}f}. Un BUY LIMIT requiere precio actual > entrada.")
        mt5.shutdown()
        return

    conf = input("Confirmar envio de orden a MT5 Demo? (S/N): ").strip().upper()
    if conf != "S":
        print("[CANCELADO] No se envio ninguna orden.")
        mt5.shutdown()
        return

    request = {
        "action": mt5.TRADE_ACTION_PENDING,
        "symbol": sym,
        "volume": float(lote),
        "type": mt5.ORDER_TYPE_BUY_LIMIT,
        "price": precio_entrada,
        "sl": sl,
        "tp": tp,
        "deviation": 20,
        "magic": 20261230,
        "comment": "Lab_Hibrido_IA_T1",
        "type_time": mt5.ORDER_TIME_SPECIFIED,
        "expiration": int(expiracion.timestamp()),
        "type_filling": obtener_filling_mode(info),
    }

    res = mt5.order_send(request)
    if res is None:
        print(f"[ERROR CRITICO] order_send devolvio None. Error MT5: {mt5.last_error()}")
    elif res.retcode != mt5.TRADE_RETCODE_DONE:
        print(f"[RECHAZADA] Codigo MT5: {res.retcode} | Detalle: {res.comment}")
        if res.retcode == 10027:
            print(" -> SOLUCION: Activa el boton verde 'Trading algoritmico' en la barra superior de MT5.")
    else:
        print(f"\n[EXITO] Orden BUY LIMIT colocada en MT5! Ticket #{res.order} | Precio={res.price:.{dig}f} | Vol={res.volume}")

    mt5.shutdown()

if __name__ == "__main__":
    main()
