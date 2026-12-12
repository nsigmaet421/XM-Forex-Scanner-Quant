import numpy as np
from itertools import combinations


def cpcv_splits(n_samples, n_groups=6, n_test=2, purge=0, embargo=0):
    if n_groups < n_test or n_samples < n_groups * 10:
        return
    groups = np.array_split(np.arange(n_samples), n_groups)
    for test_combo in combinations(range(n_groups), n_test):
        test_idx = np.concatenate([groups[i] for i in test_combo])
        train_idx = np.concatenate([groups[i] for i in range(n_groups) if i not in test_combo])
        if purge > 0 or embargo > 0:
            tmin = int(test_idx.min())
            tmax = int(test_idx.max())
            keep = (train_idx < tmin - purge) | (train_idx > tmax + embargo)
            train_idx = train_idx[keep]
        if len(train_idx) < 50:
            continue
        yield train_idx, test_idx

