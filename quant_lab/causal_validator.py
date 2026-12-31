import sys
import numpy as np
import pandas as pd

def parcial_corr(x: np.ndarray, y: np.ndarray, z: np.ndarray) -> float:
    """Calcula la correlacion parcial entre X e Y controlando por Z."""
    rx = x - np.polyval(np.polyfit(z, x, 1), z)
    ry = y - np.polyval(np.polyfit(z, y, 1), z)
    sx, sy = float(np.std(rx)), float(np.std(ry))
    if sx < 1e-12 or sy < 1e-12:
        return 0.0
    return float(np.corrcoef(rx, ry)[0, 1])

def auditar_colisionadores(df_feat: pd.DataFrame, target_col: str) -> list[dict]:
    """Detecta colisionadores (Factor Mirage 2026) mediante independencia marginal vs dependencia condicional."""
    y = df_feat[target_col].values
    cols = [c for c in df_feat.columns if c != target_col]
    resultados = []

    for c in cols:
        z = df_feat[c].values
        corr_directa = float(np.corrcoef(z, y)[0, 1])
        es_colisionador = False
        evidencia = "OK_CAUSAL_CLEAN"

        for x_col in cols:
            if x_col == c:
                continue
            x = df_feat[x_col].values
            c_xy = abs(float(np.corrcoef(x, y)[0, 1]))
            c_xy_dado_z = abs(parcial_corr(x, y, z))
            # Regla de Colisionador (Berkson / Factor Mirage): X e Y marginalmente independientes, pero correlacionados al condicionar en Z
            if c_xy < 0.08 and (c_xy_dado_z - c_xy) > 0.18:
                es_colisionador = True
                evidencia = f"VETO_COLISIONADOR (Induce sesgo con {x_col}: {c_xy:.2f}->{c_xy_dado_z:.2f})"
                break

        resultados.append({
            "feature": c,
            "corr_target": round(corr_directa, 4),
            "collider_veto": es_colisionador,
            "status": evidencia,
        })
    return resultados

def main() -> None:
    # 1. METROLOGIA RAM (Grafo sintetico X -> C <- Y donde X e Y son independientes)
    rng = np.random.default_rng(42)
    X = rng.normal(0, 1, 1500)
    Y = rng.normal(0, 1, 1500)
    C = 0.8 * X + 0.8 * Y + rng.normal(0, 0.2, 1500)
    df_syn = pd.DataFrame({"X_causa": X, "C_colisionador": C, "Y_target": Y})
    res_syn = {r["feature"]: r for r in auditar_colisionadores(df_syn, "Y_target")}
    if not res_syn["C_colisionador"]["collider_veto"] or res_syn["X_causa"]["collider_veto"]:
        print("[FALLO METROLOGIA RAM] El detector no aislo el colisionador.")
        return
    print(f"[METROLOGIA RAM: PASS] Filtro Anti-Factor Mirage calibrado -> {res_syn['C_colisionador']['status']}\n")

    # 2. AUDITORIA CAUSAL EN VIVO SOBRE HISTORICO DE PRODUCCION (GOLD y BTCUSD)
    activos = [sys.argv[1].replace("#", "")] if len(sys.argv) >= 2 else ["GOLD", "BTCUSD"]
    for sym in activos:
        df = pd.read_csv(f"quant_lab/data_cache/{sym}_H1.csv")
        cl = df["close"].astype(float)
        tr = np.maximum(df["high"] - df["low"], np.maximum((df["high"] - cl.shift(1)).abs(), (df["low"] - cl.shift(1)).abs()))
        atr = tr.rolling(14).mean()

        sub = pd.DataFrame({
            "Z_EMA50": (cl - cl.ewm(span=50).mean()) / np.maximum(atr, 1e-9),
            "RVOL_24h": df["tick_volume"] / np.maximum(df["tick_volume"].rolling(24).mean(), 1.0),
            "Mom_4h": (cl - cl.shift(4)) / np.maximum(atr, 1e-9),
            "Range_ATR": (df["high"] - df["low"]) / np.maximum(atr, 1e-9),
            "Ret_Futuro_4h": np.log(cl.shift(-4) / cl),
        }).dropna()

        print("=" * 104)
        print(f" KAIZEN #5 (ANTI-FACTOR MIRAGE 2026) — AUDITORIA DE COLISIONADORES CAUSALES | {sym} ({len(sub)} velas H1)")
        print("=" * 104)
        for item in auditar_colisionadores(sub, "Ret_Futuro_4h"):
            print(f"  * {item['feature']:<14} | Corr Target={item['corr_target']:+.4f} | Veto={str(item['collider_veto']):<5} | {item['status']}")
        print("=" * 104)

if __name__ == "__main__":
    main()