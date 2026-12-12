from pathlib import Path

p = Path("xm_forex/hft_stochastic.py")
txt = p.read_text(encoding="utf-8")

old = """        cut = int(len(X) * 0.70)
        if len(np.unique(yv[:cut])) < 2 or len(np.unique(yv[cut:])) < 2:
            continue

        clf = make_pipeline(StandardScaler(), LogisticRegression(C=0.25, max_iter=300)).fit(X[:cut], yv[:cut])
        probs_oos = clf.predict_proba(X[cut:])[:, 1]
        auc_oos = float(roc_auc_score(yv[cut:], probs_oos))"""

new = """        cut = int(len(X) * 0.70)
        train_end = cut - h          # PURGA
        test_start = cut + h         # EMBARGO
        if train_end < 200 or test_start >= len(X):
            continue
        if len(np.unique(yv[:train_end])) < 2 or len(np.unique(yv[test_start:])) < 2:
            continue

        clf = make_pipeline(StandardScaler(), LogisticRegression(C=0.25, max_iter=300)).fit(X[:train_end], yv[:train_end])
        probs_oos = clf.predict_proba(X[test_start:])[:, 1]
        auc_oos = float(roc_auc_score(yv[test_start:], probs_oos))"""

if old in txt:
    txt = txt.replace(old, new)
    print("[OK] purge+embargo anadidos a train_and_score_horizons")
else:
    print("[WARN] patron no encontrado")

p.write_text(txt, encoding="utf-8")
import py_compile
py_compile.compile(str(p), doraise=True)
print("[OK] compila")
