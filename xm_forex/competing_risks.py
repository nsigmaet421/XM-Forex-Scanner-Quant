import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline


def build_3state_label(opens, highs, lows, closes, sl_pips, tp_pips, horizon, pip=0.01, direction="BUY"):
    """Build 3-state label: 0=Timeout, 1=TP, 2=SL.
    Conservative: if both touched in same bar, SL wins.
    """
    n = len(opens) - horizon - 1
    y = np.zeros(n, dtype=int)
    for i in range(n):
        ep = opens[i + 1]
        if direction == "BUY":
            sl_px = ep - sl_pips * pip
            tp_px = ep + tp_pips * pip
            sl_hits = lows[i+1:i+1+horizon] <= sl_px
            tp_hits = highs[i+1:i+1+horizon] >= tp_px
        else:
            sl_px = ep + sl_pips * pip
            tp_px = ep - tp_pips * pip
            sl_hits = highs[i+1:i+1+horizon] >= sl_px
            tp_hits = lows[i+1:i+1+horizon] <= tp_px
        t_sl = int(np.argmax(sl_hits)) if sl_hits.any() else 10**9
        t_tp = int(np.argmax(tp_hits)) if tp_hits.any() else 10**9
        if t_sl < t_tp:
            y[i] = 2
        elif t_tp < t_sl:
            y[i] = 1
        else:
            y[i] = 0
    return y


def fit_3state_model(X_train, y_train):
    """Multinomial logistic regression for 3-state competing risks."""
    clf = make_pipeline(
        StandardScaler(),
        LogisticRegression(C=0.2, max_iter=500)
    )
    clf.fit(X_train, y_train)
    return clf
