# Verificador automatico: 11 chequeos en orden.
import os
import subprocess
import sys
import traceback
from pathlib import Path


def find_root():
    here = Path.cwd()
    if (here / "xm_forex").is_dir():
        return here
    for cand in sorted(here.iterdir()):
        if cand.is_dir() and (cand / "xm_forex").is_dir():
            return cand
    return None


def check_python():
    if sys.version_info < (3, 11):
        return False, "necesitas Python 3.11+"
    return True, sys.version.split()[0]


def check_paquete(root):
    sys.path.insert(0, str(root))
    try:
        import xm_forex.settings  # noqa
        return True, "paquete importable"
    except Exception as e:
        return False, repr(e)


def check_config():
    from xm_forex.settings import load_config
    cfg = load_config()
    for k in ("account", "risk", "strategy", "market", "costs", "validation"):
        if k not in cfg:
            return False, "falta seccion: " + k
    if "tf_fast" not in cfg["market"] or "tf_slow" not in cfg["market"]:
        return False, "faltan tf_fast/tf_slow en market"
    if int(cfg["risk"].get("max_simultaneous_same_currency", 0)) != 1:
        return False, "max_simultaneous_same_currency debe ser 1 en esta version"
    pairs = cfg["market"].get("pairs", [])
    return True, (
        "mode=" + str(cfg.get("mode"))
        + " | TF=" + str(cfg["market"].get("tf_fast")) + "/" + str(cfg["market"].get("tf_slow"))
        + " | pares=" + ", ".join(pairs)
        + " | balance $" + format(float(cfg["account"].get("starting_balance_mxn", 0)), ".0f") + " MXN"
    )


def check_archivos(root):
    need = [
        "xm_forex/walkforward.py", "xm_forex/montecarlo.py", "xm_forex/reports.py",
        "xm_forex/validate.py", "xm_forex/backtest.py", "xm_forex/decide.py",
        "xm_forex/history.py", "xm_forex/risk.py", "run_etapa5.py",
        "importar_mt5.py", "tests/test_etapa5.py"
    ]
    falta = [n for n in need if not (root / n).exists()]
    if falta:
        return False, "faltan: " + ", ".join(falta)
    return True, "los " + str(len(need)) + " archivos existen"


def check_imports():
    try:
        from xm_forex import (  # noqa
            walkforward, montecarlo, reports, validate, backtest, decide, history, risk
        )
        return True, "todos los modulos importan"
    except Exception as e:
        return False, repr(e)


def check_env():
    k = os.getenv("TWELVEDATA_API_KEY", "")
    if not k or k == "tu_clave_aqui":
        return False, "falta TWELVEDATA_API_KEY en .env"
    return True, "clave presente"


def check_pip_bug():
    from xm_forex import risk
    keys = [
        "contract_size", "usdjpy_fallback", "gbpusd_fallback",
        "audusd_fallback", "usdcad_fallback", "usdchf_fallback", "nzdusd_fallback"
    ]
    old = {k: risk.CFG["account"].get(k, "__missing__") for k in keys}
    try:
        risk.CFG["account"].update({
            "contract_size": 1000,
            "usdjpy_fallback": 150.0,
            "gbpusd_fallback": 1.27,
            "audusd_fallback": 0.65,
            "usdcad_fallback": 1.38,
            "usdchf_fallback": 0.88,
            "nzdusd_fallback": 0.60
        })
        v_usdjpy, _ = risk.pip_value_mxn("USD/JPY", 0.01, 150.0, 19.85)
        v_eurjpy, _ = risk.pip_value_mxn("EUR/JPY", 0.01, 160.0, 19.85)
        v_eurgbp, exact_eurgbp = risk.pip_value_mxn("EUR/GBP", 0.01, 0.85, 19.85)
        v_audcad, exact_audcad = risk.pip_value_mxn("AUD/CAD", 0.01, 0.90, 19.85)

        if v_usdjpy >= 1.0 or v_eurjpy >= 1.0 or v_eurgbp >= 1.0 or v_audcad >= 1.0:
            return False, "posible inflacion de pip value: " + str((v_usdjpy, v_eurjpy, v_eurgbp, v_audcad))

        if not (0.005 < v_usdjpy < 0.05):
            return False, "USD/JPY fuera de escala micro: " + format(v_usdjpy, ".6f")
        if not (0.015 < v_eurgbp < 0.035):
            return False, "EUR/GBP fuera de escala micro: " + format(v_eurgbp, ".6f")
        if not (0.008 < v_audcad < 0.025):
            return False, "AUD/CAD fuera de escala micro: " + format(v_audcad, ".6f")
        if exact_eurgbp or exact_audcad:
            return False, "cruces sin USD no deberian marcarse exactos con fallback"

        return True, (
            "micro OK: USDJPY=" + format(v_usdjpy, ".4f")
            + " EURJPY=" + format(v_eurjpy, ".4f")
            + " EURGBP=" + format(v_eurgbp, ".4f")
            + " AUDCAD=" + format(v_audcad, ".4f")
        )
    finally:
        for k, v in old.items():
            if v == "__missing__":
                risk.CFG["account"].pop(k, None)
            else:
                risk.CFG["account"][k] = v


def check_suite(root):
    r = subprocess.run(
        [sys.executable, "tests/test_etapa5.py"],
        cwd=root,
        capture_output=True,
        text=True,
        timeout=180
    )
    if r.returncode == 0:
        return True, "pruebas sinteticas OK"
    tail = (r.stdout + r.stderr).strip().splitlines()[-8:]
    return False, "\n".join(tail)


def check_tuberia():
    import numpy as np
    import pandas as pd
    from xm_forex.walkforward import metrics_from_trades, split_windows
    from xm_forex.montecarlo import run_montecarlo
    from xm_forex import reports

    rng = np.random.default_rng(7)
    ts = pd.date_range("2025-01-01", periods=140, freq="5h", tz="UTC")
    pnl = np.where(rng.random(140) < 0.5, rng.uniform(8, 26, 140), -rng.uniform(9, 19, 140))
    trades = pd.DataFrame({"pair": "EUR/USD", "exit_ts": ts, "pnl_mxn": pnl})

    wf = split_windows(trades, 3000.0, test_frac=0.3, n_windows=4)
    mc = run_montecarlo(trades, start_balance=3000.0, n_paths=150, seed=1)
    g = reports.evaluate_gates({
        "oos": wf["holdout"],
        "stress_oos": wf["holdout"],
        "montecarlo": mc,
        "cost_stress": 2.0
    }, {"validation": {}})

    if "verdict" not in g:
        return False, "sin veredicto"

    return True, (
        "p50=$" + format(mc.get("final_equity_p50", 0), ".0f")
        + " | ruina " + format(mc.get("prob_ruin_pct", 0), ".1f") + "%"
    )


def check_historia():
    from xm_forex.settings import CFG
    from xm_forex import history
    pair = CFG["market"]["pairs"][0]
    tf = CFG["market"].get("tf_fast", "4h")
    history.download_history(pair, tf, 500)
    df = history.load_history(pair, tf)
    if df is None or len(df) == 0:
        return False, "no se lee el cache " + tf
    return True, str(len(df)) + " velas " + tf


def check_validacion(root):
    sys.path.insert(0, str(root))
    from xm_forex.validate import run_validation
    try:
        res = run_validation(
            pairs=None,
            test_frac=0.3,
            n_windows=3,
            n_paths=200,
            seed=42,
            refresh=False,
            hist_size=500,
            write_report=True
        )
        if not res.get("ok"):
            return False, str(res.get("reason"))
        return True, (
            "trades=" + str((res.get("oos") or {}).get("trades", 0))
            + " | " + str((res.get("gates") or {}).get("verdict", ""))
        )
    except Exception as e:
        tb = traceback.format_exc().strip().splitlines()[-8:]
        return False, repr(e) + " | " + " / ".join(tb[-3:])


def main():
    root = find_root()
    if root is None:
        print("ERROR: no encuentro xm_forex. Ejecuta dentro del proyecto.")
        sys.exit(1)

    os.chdir(root)
    print("Proyecto: " + str(root))
    print("")

    chequeos = [
        ("1. Python", lambda: check_python()),
        ("2. Paquete", lambda: check_paquete(root)),
        ("3. Config dinamico", lambda: check_config()),
        ("4. Archivos", lambda: check_archivos(root)),
        ("5. Imports", lambda: check_imports()),
        ("6. Clave API", lambda: check_env()),
        ("7. Bug pip cruces", lambda: check_pip_bug()),
        ("8. Pruebas sinteticas", lambda: check_suite(root)),
        ("9. Tuberia completa", lambda: check_tuberia()),
        ("10. Historia real", lambda: check_historia()),
        ("11. Validacion real", lambda: check_validacion(root)),
    ]

    resultados = []
    for nombre, fn in chequeos:
        try:
            ok, info = fn()
        except Exception as e:
            ok, info = False, repr(e)
        resultados.append((nombre, ok, info))
        print("[" + ("OK " if ok else "FALLO") + "] " + nombre + " -> " + str(info).splitlines()[0])

    fallas = [r for r in resultados if not r[1]]
    print("")

    if not fallas:
        print("TODO PASO (" + str(len(resultados)) + " chequeos).")
        print("Siguiente: python run_etapa5.py")
    else:
        print(str(len(fallas)) + " fallaron:")
        for nombre, _, info in fallas:
            print("-" * 50)
            print(nombre + ":")
            print(info)


if __name__ == "__main__":
    main()
