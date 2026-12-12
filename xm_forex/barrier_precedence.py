def resolve_barrier(bar_high, bar_low, entry, sl, tp, direction):
    if direction == "BUY":
        hit_sl = bar_low <= sl
        hit_tp = bar_high >= tp
    else:
        hit_sl = bar_high >= sl
        hit_tp = bar_low <= tp
    if hit_sl and hit_tp:
        return ("SL", sl, "SL_first_conservative")
    if hit_sl:
        return ("SL", sl, "SL_only")
    if hit_tp:
        return ("TP", tp, "TP_only")
    return (None, None, "no_hit")

