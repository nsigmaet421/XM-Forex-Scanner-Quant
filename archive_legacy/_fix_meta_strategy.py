from pathlib import Path
p = Path("_test_meta_strategy.py")
txt = p.read_text(encoding="utf-8")

# Fix 1: alinear X a n - h - 1 dentro del bloque de safety models
old = '''safety_models = {}
for h_safe in [1, 10]:
    y_safe = build_safety_label(h_safe, sl_map[h_safe])
    train_end = cut - h_safe
    if train_end < 500:
        continue
    clf = make_pipeline(StandardScaler(), LogisticRegression(C=0.2, max_iter=500))
    clf.fit(X_all[:train_end], y_safe[:train_end])
    p_oos = clf.predict_proba(X_all[cut:])[:, 1]
    auc = roc_auc_score(y_safe[cut:], p_oos)
    safety_models[h_safe] = {"model": clf, "auc": auc, "p_oos": p_oos}
    print("Capa 1 | safety_" + str(h_safe) + "m: AUC OOS = " + format(auc, ".3f"))'''

new = '''safety_models = {}
for h_safe in [1, 10]:
    y_safe = build_safety_label(h_safe, sl_map[h_safe])
    n_h = len(y_safe)              # = n - h_safe - 1
    X_trunc = X_all[:n_h]          # alinear X al mismo tamano
    train_end = cut - h_safe
    if train_end < 500:
        continue
    clf = make_pipeline(StandardScaler(), LogisticRegression(C=0.2, max_iter=500))
    clf.fit(X_trunc[:train_end], y_safe[:train_end])
    p_oos = clf.predict_proba(X_trunc[cut:])[:, 1]
    auc = roc_auc_score(y_safe[cut:], p_oos)
    safety_models[h_safe] = {"model": clf, "auc": auc}
    print("Capa 1 | safety_" + str(h_safe) + "m: AUC OOS = " + format(auc, ".3f"))'''

if old not in txt:
    print("[ERROR] bloque de safety no encontrado")
else:
    txt = txt.replace(old, new)
    p.write_text(txt, encoding="utf-8")
    print("[FIX OK] safety models alineados a n - h - 1")
    import py_compile
    py_compile.compile(str(p), doraise=True)
    print("[OK] compila")
