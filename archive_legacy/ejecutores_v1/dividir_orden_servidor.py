from datetime import datetime, timedelta, timezone
import MetaTrader5 as mt5

MAGIC_LAB = 20261230

def obtener_filling_mode(info) -> int:
    fm = info.filling_mode
    if fm & 1:
        return mt5.ORDER_FILLING_FOK
    if fm & 2:
        return mt5.ORDER_FILLING_IOC
    return mt5.ORDER_FILLING_RETURN

def main() -> None:
    if not mt5.initialize():
        print("[ERROR] Abre MetaTrader 5.")
        return

    acc = mt5.account_info()
    if not acc or acc.trade_mode != mt5.ACCOUNT_TRADE_MODE_DEMO:
        print("[BLOQUEO] Solo cuentas DEMO.")
        mt5.shutdown()
        return

    # 1. Cancelar orden unica previa del laboratorio
    for o in (mt5.orders_get() or []):
        if o.magic == MAGIC_LAB:
            mt5.order_send({"action": mt5.TRADE_ACTION_REMOVE, "order": o.ticket})
            print(f"[OK] Orden previa #{o.ticket} cancelada.")

    sym = "BTCUSD#" if mt5.symbol_info("BTCUSD#") else "BTCUSD"
    info = mt5.symbol_info(sym)
    dig = info.digits
    exp = int((datetime.now(timezone.utc) + timedelta(hours=4)).timestamp())
    fm = obtener_filling_mode(info)

    ordenes = [
        {"vol": 0.02, "tp": round(50454.60, dig), "tag": "Lab_IA_TP1"},
        {"vol": 0.01, "tp": round(50989.20, dig), "tag": "Lab_IA_TP2"},
    ]

    for item in ordenes:
        res = mt5.order_send({
            "action": mt5.TRADE_ACTION_PENDING,
            "symbol": sym,
            "volume": item["vol"],
            "type": mt5.ORDER_TYPE_BUY_LIMIT,
            "price": round(49920.00, dig),
            "sl": round(49385.40, dig),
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
