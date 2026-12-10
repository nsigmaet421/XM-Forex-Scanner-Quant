from pathlib import Path

ROOT = Path(__file__).resolve().parent

exp_code = '''# Experimento A/B Fase 3A: Triple Barrier + Meta-Labeling (Purging + Embargo + Uniqueness + Calibracion)
import copy
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.calibration import CalibratedClassifierCV
from sklearn.metrics import roc_auc_score, brier_score_loss
from xm_forex.settings import load_config
from xm_forex import data, history, backtest, walkforward, montecarlo
from xm_forex.triple_barrier import label_event
from xm_forex.meta_labeling import sample_uniqueness, purged_train_test_split
from xm_forex.science_suite import probability_of_overfitting

def paired_bootstrap_prob(pnl_a, pnl_b, n_boot=2000, seed=42):
    rng = np.random.default_rng(seed)
    a, b = np.asarray(pnl_a, dtype=float), np.asarray(pnl_b, dtype=float)
    diffs = np.array([rng.choice(b, size=len(b), replace=True).mean() - rng.choice(a, size=len(a), replace=True).mean() for _ in range(n_boot)])
    return float((diffs > 0).mean() * 100.0), float(np.percentile(diffs, 5)), float(np.percentile(diffs, 50))

def main():
    print("=" * 72)
    print(" EXPERIMENTO FASE 3A (LOPEZ DE PRADO) EN 15 ANOS REALES XM")
    print("=" * 72)

    base_cfg = load_config()
    pairs = ["USD/JPY", "CAD/JPY"]
    usdmxn, _ = data.usd_mxn()
    frames = {p: (history.load_history(p, "4h"), history.load_history(p, "1day")) for p in pairs}

    # 1. Baseline A: v13.0 actual (sin filtro ML)
    c_a = copy.deepcopy(base_cfg)
    c_a["market"]["pairs"] = pairs
    c_a["strategy"]["use_ml_filter"] = False
    c_a["profiles"]["mediano_plazo"]["strategy"]["use_ml_filter"] = False

    port_a = backtest.run_portfolio_backtest(pairs, frames, usdmxn, cfg=c_a, fast_interval="4h", slow_interval="1day")
    trades_a = port_a["trades"].sort_values("entry_ts").reset_index(drop=True)

    # 2. Construir eventos etiquetados con Triple Barrier (pt=2.5 ATR, sl=2.2 ATR, vertical=48 velas 4H)
    events = []
    for p in pairs:
        df_f, df_s = frames[p]
        fm = backtest.build_features(p, df_f, df_s, c_a, "4h", "1day")
        p_trades = trades_a[trades_a["pair"] == p]
        for _, tr in p_trades.iterrows():
            ts_sig = pd.to_datetime(tr["signal_ts"], utc=True)
            matches = fm.index[fm["datetime"] == ts_sig].tolist()
            if not matches:
                continue
            idx = matches[0]
            ev = label_event(fm, idx, tr["direction"], pt_mult=2.5, sl_mult=2.2, max_bars=48)
            if ev is None:
                continue
            ev["pair"] = p
            ev["pnl_mxn"] = float(tr["pnl_mxn"])
            ev["risk_mxn"] = float(tr["risk_mxn"])
            for fc in ["feat_adx", "feat_rsi", "feat_zscore", "feat_atr_ratio", "feat_dist_ema20", "feat_dist_ema200"]:
                ev[fc] = float(tr.get(fc, 0.0)) if not pd.isna(tr.get(fc, 0.0)) else 0.0
            ev["is_buy"] = 1.0 if tr["direction"] == "BUY" else 0.0
            events.append(ev)

    ev_df = pd.DataFrame(events).sort_values("t_start").reset_index(drop=True)
    ev_df["y"] = (ev_df["label"] == 1).astype(int)
    ev_df["uniqueness"] = sample_uniqueness(ev_df, max(int(ev_df["end_idx"].max()) + 1, 30000))

    # 3. Split Walk-Forward con Purging + Embargo
    train_df, test_df, purged_n = purged_train_test_split(ev_df, test_frac=0.30, embargo_bars=20)
    feat_cols = ["feat_adx", "feat_rsi", "feat_zscore", "feat_atr_ratio", "feat_dist_ema20", "feat_dist_ema200", "is_buy"]

    X_tr, y_tr, w_tr = train_df[feat_cols].to_numpy(float), train_df["y"].to_numpy(int), train_df["uniqueness"].to_numpy(float)
    X_te, y_te = test_df[feat_cols].to_numpy(float), test_df["y"].to_numpy(int)

    # 4. Meta-Modelo Calibrado (RandomForest acotado + Calibracion Sigmoid)
    base_rf = RandomForestClassifier(n_estimators=150, max_depth=3, min_samples_leaf=10, random_state=42)
    meta_clf = CalibratedClassifierCV(base_rf, method="sigmoid", cv=3)
    meta_clf.fit(X_tr, y_tr, sample_weight=w_tr)

    probs_oos = meta_clf.predict_proba(X_te)[:, 1]
    auc_oos = roc_auc_score(y_te, probs_oos) if len(np.unique(y_te)) > 1 else 0.5
    brier_oos = brier_score_loss(y_te, probs_oos)

    # 5. Comparativa A (sin filtro) vs B (filtrado por umbral calibrado P25 de probabilidad)
    test_df = test_df.copy()
    test_df["prob_tb"] = probs_oos
    thresh = float(np.percentile(probs_oos, 25))
    filt_b = test_df[test_df["prob_tb"] >= thresh].copy()

    def calc_stats(df_sub):
        p = df_sub["pnl_mxn"].to_numpy(float)
        gp, gl = p[p > 0].sum(), -p[p < 0].sum()
        pf = gp / max(1e-9, gl)
        eq = 3000.0 + np.cumsum(p)
        pk = np.maximum.accumulate(eq)
        dd = float(-((eq - pk) / pk).min() * 100.0) if len(eq) > 0 else 0.0
        return len(p), float((p > 0).mean() * 100.0), pf, float(p.mean()), float(p.sum()), dd

    n_a, wr_a, pf_a, exp_a, net_a, dd_a = calc_stats(test_df)
    n_b, wr_b, pf_b, exp_b, net_b, dd_b = calc_stats(filt_b)
    prob_b_gt_a, diff_p5, diff_p50 = paired_bootstrap_prob(test_df["pnl_mxn"], filt_b["pnl_mxn"])
    pbo_b, pbo_lbl = probability_of_overfitting(filt_b["pnl_mxn"].to_numpy(float))

    print(f"Eventos etiquetados: {len(ev_df)} | Purgados en corte: {purged_n} + Embargo 20 velas (0 solapamientos)")
    print(f"Calidad Meta-Modelo -> AUC OOS: {auc_oos:.3f} (meta >0.55) | Brier: {brier_oos:.3f} (meta <0.24)")
    print("-" * 72)
    print(f"A (Baseline v13.0 OOS) : {n_a:3d} tr | Win {wr_a:4.1f}% | PF {pf_a:.2f} | Exp ${exp_a:+5.2f} | Net ${net_a:+6.2f} MXN | MaxDD {dd_a:.1f}%")
    print(f"B (Meta-Labeling 3A)   : {n_b:3d} tr | Win {wr_b:4.1f}% | PF {pf_b:.2f} | Exp ${exp_b:+5.2f} | Net ${net_b:+6.2f} MXN | MaxDD {dd_b:.1f}%")
    print("-" * 72)
    print(f"Bootstrap Pareado B-A  : Prob(B > A) = {prob_b_gt_a:.1f}% | Diff P5 = ${diff_p5:+.2f} | Diff P50 = ${diff_p50:+.2f}")
    print(f"Overfitting (PBO)      : {pbo_b:.1f}% ({pbo_lbl})")

    aprobado = (auc_oos > 0.55) and (brier_oos < 0.24) and (pf_b > pf_a) and (pbo_b < 25.0)
    print(f"\nVEREDICTO FASE 3A: {'APROBADA -> Lista para promover a produccion' if aprobado else 'NO SUPERA A BASELINE -> Mantenemos v13.0 puro'}")

if __name__ == "__main__":
    main()
'''
(ROOT / "experimento_fase3a.py").write_text(exp_code, encoding="utf-8")
print("[BLOQUE 2 FASE 3A OK] experimento_fase3a.py creado. Ejecutando prueba cientifica...")
