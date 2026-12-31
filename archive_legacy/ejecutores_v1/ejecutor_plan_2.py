from datetime import datetime, timedelta, timezone
import MetaTrader5 as mt5

MAGIC_LAB = 20261231

def obtener_filling_mode(info) -> int:
    fm = info.filling_mode
    if fm & 1:
        return mt5.ORDER_FILLING_FOK
    if fm & 2:
        return mt5.ORDER_FILLING_IOC
    return mt5.ORDER_FILLING_RETURN

def main() -> None:
    if not mt5.initialize():
        print("[ERROR] Abre MetaTrader 5 antes de ejecutar.")
        return

    acc = mt5.account_info()
    if not acc or acc.trade_mode != mt5.ACCOUNT_TRADE_MODE_DEMO:
        print("[BLOQUEO] Solo permitido en cuentas DEMO.")
        mt5.shutdown()
        return

    sym = "BTCUSD#" if mt5.symbol_info("BTCUSD#") else "BTCUSD"
    info = mt5.symbol_info(sym)
    tk = mt5.symbol_info_tick(sym)
    dig = info.digits

    entrada = round(48680.00, dig)
    sl = round(48100.00, dig)
    exp = int((datetime.now(timezone.utc) + timedelta(hours=4)).timestamp())
    fm = obtener_filling_mode(info)

    print("=" * 94)
    print(f" PLAN OPERATIVO #2 (31-DIC-2026) | {sym} | Bid={tk.bid:.{dig}f} Ask={tk.ask:.{dig}f}")
    print(f" Entrada Buy Limit: {entrada:.{dig}f} | SL: {sl:.{dig}f} | Riesgo Total: $17.40 USD (1.94%)")
    print("=" * 94)

    if tk.ask <= entrada:
        print(f"[AVISO] El precio actual ({tk.ask:.{dig}f}) ya esta en zona de entrada ({entrada:.{dig}f}).")
        mt5.shutdown()
        return

    conf = input("Confirmar envio de las 2 ordenes autonomas a MT5 Demo? (S/N): ").strip().upper()
    if conf != "S":
        print("[CANCELADO]")
        mt5.shutdown()
        return

    ordenes = [
        {"vol": 0.02, "tp": round(49260.00, dig), "tag": "Lab_IA_31Dic_TP1"},
        {"vol": 0.01, "tp": round(49840.00, dig), "tag": "Lab_IA_31Dic_TP2"},
    ]

    for item in ordenes:
        res = mt5.order_send({
            "action": mt5.TRADE_ACTION_PENDING,
            "symbol": sym,
            "volume": item["vol"],
            "type": mt5.ORDER_TYPE_BUY_LIMIT,
            "price": entrada,
            "sl": sl,
            "tp": item["tp"],
            "deviation": 20,
            "magic": MAGIC_LAB,
            "comment": item["tag"],
            "type_time": mt5.ORDER_TIME_SPECIFIED,
            "expiration": exp,
            "type_filling": fm,
        })
        if res and res.retcode == mt5.TRADE_RETCODE_DONE:
            print(f"[EXITO] {item['tag']} colocada | Ticket #{res.order} | Vol={item['vol']} | TP={item['tp']:.{dig}f}")
        else:
            print(f"[ERROR] {item['tag']}: {getattr(res, 'comment', 'None')}")

    mt5.shutdown()

if __name__ == "__main__":
    main()
