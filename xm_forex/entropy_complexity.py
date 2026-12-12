import numpy as np
from itertools import permutations


def permutation_entropy(series, m=3, tau=1):
    """Normalized permutation entropy (Bandt-Pompe)."""
    x = np.asarray(series, dtype=float)
    n = len(x) - (m - 1) * tau
    if n <= 0:
        return 0.0
    perms = list(permutations(range(m)))
    idx = {p: i for i, p in enumerate(perms)}
    counts = np.zeros(len(perms))
    for i in range(n):
        pattern = tuple(np.argsort(x[i:i + m * tau:tau]))
        counts[idx[pattern]] += 1
    probs = counts / counts.sum()
    probs = probs[probs > 0]
    H = -np.sum(probs * np.log(probs))
    return float(H / np.log(len(perms)))


def statistical_complexity(series, m=3, tau=1):
    """Jensen-Shannon complexity (Martin-Plastino-Rosso)."""
    x = np.asarray(series, dtype=float)
    n = len(x) - (m - 1) * tau
    if n <= 0:
        return 0.0
    perms = list(permutations(range(m)))
    idx = {p: i for i, p in enumerate(perms)}
    counts = np.zeros(len(perms))
    for i in range(n):
        pattern = tuple(np.argsort(x[i:i + m * tau:tau]))
        counts[idx[pattern]] += 1
    P = counts / counts.sum()
    U = np.ones(len(perms)) / len(perms)
    # Jensen-Shannon divergence
    M = 0.5 * (P + U)
    def _kl(a, b):
        mask = a > 0
        return np.sum(a[mask] * np.log(a[mask] / b[mask]))
    jsd = 0.5 * _kl(P, M) + 0.5 * _kl(U, M)
    H = -np.sum(P[P > 0] * np.log(P[P > 0]))
    H_norm = H / np.log(len(perms))
    Q0 = -2.0 / (((len(perms) + 1) / len(perms)) * np.log(len(perms) + 1) - 2 * np.log(2 * len(perms)) + np.log(len(perms)))
    Q = Q0 * jsd * H_norm
    return float(Q)


def entropy_complexity_features(series, window=60, m=3):
    """Rolling entropy and complexity (vectorized over rolling windows)."""
    x = np.asarray(series, dtype=float)
    n = len(x)
    H = np.zeros(n)
    C = np.zeros(n)
    for i in range(window, n):
        seg = x[i-window:i]
        H[i] = permutation_entropy(seg, m=m)
        C[i] = statistical_complexity(seg, m=m)
    return H, C
