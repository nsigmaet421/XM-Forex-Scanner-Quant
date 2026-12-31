import sys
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

def conectar_demo() -> object | None:
    if not mt5.initialize():
        print("[ERROR] Abre MetaTrader 5 antes de ejecutar el gestor.")
        return None
    acc = mt5.account_info()
    if not acc or acc.trade_mode != mt5.ACCOUNT_TRADE_MODE_DEMO:
        print("[BLOQUEO POKA-YOKE] Operacion permitida UNICAMENTE en cuentas DEMO.")
        mt5.shutdown()
        return None
    return acc

def colocar_orden_dividida(sym: str, tipo_str: str, precio: float, sl: float, tp1: float, tp2: float, vol_total: float, exp_horas: int = 4) -> None:
    info = mt5.symbol_info(sym)
    tk = mt5.symbol_info_tick(sym)
    if not info or not tk:
        print(f"[ERROR] Simbolo {sym} no disponible.")
        return

    mt5.symbol_select(sym, True)
    dig = info.digits
    paso = info.volume_step if info.volume_step > 0 else 0.01
    vmin = info.volume_min

    # Dividir 65% TP1 y 35% TP2 respetando el step minimo del broker
    if vol_total >= vmin * 2:
        v1 = round(max(vmin, (round((vol_total * 0.65) / paso) * paso)), 3)
        v2 = round(max(vmin, round((vol_total - v1) / paso) * paso), 3)
        tramos = [(v1, round(tp1, dig), "Lab_IA_TP1"), (v2, round(tp2, dig), "Lab_IA_TP2")]
    else:
        tramos = [(round(vmin, 3), round(tp1, dig), "Lab_IA_Unico")]

    fm = obtener_filling_mode(info)
    exp_ts = int((datetime.now(timezone.utc) + timedelta(hours=exp_horas)).timestamp())
    tipo_map = {
        "BUY_LIMIT": (mt5.TRADE_ACTION_PENDING, mt5.ORDER_TYPE_BUY_LIMIT),
        "SELL_LIMIT": (mt5.TRADE_ACTION_PENDING, mt5.ORDER_TYPE_SELL_LIMIT),
        "BUY": (mt5.TRADE_ACTION_DEAL, mt5.ORDER_TYPE_BUY),
        "SELL": (mt5.TRADE_ACTION_DEAL, mt5.ORDER_TYPE_SELL),
    }
    if tipo_str not in tipo_map:
        print("[ERROR] Tipo invalido. Usa: BUY, SELL, BUY_LIMIT o SELL_LIMIT.")
        return

    accion, tipo_mt5 = tipo_map[tipo_str]
    print("=" * 92)
    print(f" ORDEN LISTA PARA SERVIDOR XM | {sym} | {tipo_str} | Entrada={precio:.{dig}f} | SL={sl:.{dig}f}")
    for v, t_px, tag in tramos:
        print(f"  -> Tramo {tag:<12}: Vol={v} | TP={t_px:.{dig}f}")
    print("=" * 92)

    if input("Confirmar envio a MT5 Demo? (S/N): ").strip().upper() != "S":
        print("[CANCELADO POR OPERADOR]")
        return

    for v, t_px, tag in tramos:
        px_envio = (tk.ask if tipo_str == "BUY" else tk.bid) if accion == mt5.TRADE_ACTION_DEAL else round(precio, dig)
        req = {
            "action": accion,
            "symbol": sym,
            "volume": v,
            "type": tipo_mt5,
            "price": px_envio,
            "sl": round(sl, dig),
            "tp": t_px,
            "deviation": 20,
            "magic": MAGIC_LAB,
            "comment": tag,
            "type_filling": fm,
        }
        if accion == mt5.TRADE_ACTION_PENDING:
            req["type_time"] = mt5.ORDER_TIME_SPECIFIED
            req["expiration"] = exp_ts

        res = mt5.order_send(req)
        if res and res.retcode == mt5.TRADE_RETCODE_DONE:
            print(f"[EXITO] {tag} ejecutada | Ticket #{res.order} | Vol={v}")
        else:
            print(f"[ERROR] {tag}: {getattr(res, 'comment', 'None')}")

def modificar_pendientes(sym: str, nuevo_px: float, nuevo_sl: float, nuevo_tp1: float, nuevo_tp2: float) -> None:
    ordenes = [o for o in (mt5.orders_get() or []) if o.symbol == sym]
    if not ordenes:
        print(f"[INFO] No hay ordenes pendientes activas en {sym}.")
        return
    info = mt5.symbol_info(sym)
    dig = info.digits if info else 2
    # Ordenar por volumen descendente (el mayor corresponde a TP1)
    ordenes.sort(key=lambda x: x.volume_current, reverse=True)
    for idx, o in enumerate(ordenes):
        tp_obj = round(nuevo_tp1 if idx == 0 else nuevo_tp2, dig)
        res = mt5.order_send({
            "action": mt5.TRADE_ACTION_MODIFY,
            "order": o.ticket,
            "price": round(nuevo_px, dig),
            "sl": round(nuevo_sl, dig),
            "tp": tp_obj,
            "expiration": o.time_expiration,
        })
        print(f"Ticket #{o.ticket} -> {getattr(res, 'comment', 'None')} (Entrada={nuevo_px:.{dig}f} | SL={nuevo_sl:.{dig}f} | TP={tp_obj:.{dig}f})")

def cancelar_pendientes(sym: str | None = None) -> None:
    ordenes = mt5.orders_get() or []
    for o in ordenes:
        if sym is None or o.symbol == sym:
            res = mt5.order_send({"action": mt5.TRADE_ACTION_REMOVE, "order": o.ticket})
            print(f"Cancelacion Ticket #{o.ticket} ({o.symbol}) -> {getattr(res, 'comment', 'None')}")

def main() -> None:
    acc = conectar_demo()
    if not acc:
        return

    args = sys.argv[1:]
    if not args or args[0].upper() == "ESTADO":
        ordenes = mt5.orders_get() or []
        pos = mt5.positions_get() or []
        print(f"Cuenta #{acc.login} | Balance: ${acc.balance:.2f} | Posiciones: {len(pos)} | Pendientes: {len(ordenes)}")
        for p in pos:
            print(f"  [ABIERTA]   #{p.ticket} {p.symbol} | Vol={p.volume} | PnL=${p.profit:+.2f}")
        for o in ordenes:
            print(f"  [PENDIENTE] #{o.ticket} {o.symbol} | Vol={o.volume_current} | Px={o.price_open} | SL={o.sl} | TP={o.tp}")
    elif args[0].upper() == "NUEVA" and len(args) >= 8:
        colocar_orden_dividida(args[1], args[2].upper(), float(args[3]), float(args[4]), float(args[5]), float(args[6]), float(args[7]))
    elif args[0].upper() == "MODIFICAR" and len(args) >= 6:
        modificar_pendientes(args[1], float(args[2]), float(args[3]), float(args[4]), float(args[5]))
    elif args[0].upper() == "CANCELAR":
        cancelar_pendientes(args[1] if len(args) > 1 else None)
    else:
        print("Uso:")
        print("  py gestor_ordenes.py ESTADO")
        print("  py gestor_ordenes.py NUEVA <SIMBOLO> <TIPO> <PRECIO> <SL> <TP1> <TP2> <VOL_TOTAL>")
        print("  py gestor_ordenes.py MODIFICAR <SIMBOLO> <PRECIO> <SL> <TP1> <TP2>")
        print("  py gestor_ordenes.py CANCELAR [SIMBOLO]")

    mt5.shutdown()

if __name__ == "__main__":
    main()
