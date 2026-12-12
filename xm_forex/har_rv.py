import numpy as np
from sklearn.linear_model import LinearRegression


def build_har_features(rv_series, lags=(1, 5, 22)):
    """HAR-RV features: daily, weekly, monthly realized volatility averages."""
    rv = np.asarray(rv_series, dtype=float)
    feats = {}
    for lag in lags:
        feats["rv_" + str(lag)] = np.convolve(rv, np.ones(lag) / lag, mode="full")[:len(rv)]
    return feats


def fit_har_rv(rv_series, target_series, lags=(1, 5, 22)):
    feats = build_har_features(rv_series, lags)
    X = np.column_stack([feats["rv_" + str(l)] for l in lags])
    y = np.asarray(target_series, dtype=float)
    mask = np.isfinite(y) & np.all(np.isfinite(X), axis=1)
    X, y = X[mask], y[mask]
    if len(X) < 50:
        return None
    model = LinearRegression().fit(X, y)
    r2 = float(model.score(X, y))
    return {"model": model, "lags": lags, "r2": r2}


def predict_har_rv(model_dict, rv_series, lags=(1, 5, 22)):
    feats = build_har_features(rv_series, lags)
    x_now = np.array([[feats["rv_" + str(l)][-1] for l in lags]])
    return float(model_dict["model"].predict(x_now)[0])
