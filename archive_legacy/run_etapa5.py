# CLI de Etapa 5.
import argparse
from xm_forex.validate import run_validation


def main():
    p = argparse.ArgumentParser(description="Etapa 5 v6.0.0: backtest de cartera + walk-forward + Monte Carlo")
    p.add_argument("--pairs", nargs="*", default=None)
    p.add_argument("--test-frac", type=float, default=0.30)
    p.add_argument("--windows", type=int, default=4)
    p.add_argument("--paths", type=int, default=2000)
    p.add_argument("--block", type=int, default=10)
    p.add_argument("--seed", type=int, default=42)
    p.add_argument("--stress", type=float, default=2.0)
    p.add_argument("--hist-size", type=int, default=5000)
    p.add_argument("--refresh", action="store_true")
    p.add_argument("--no-report", action="store_true")
    a = p.parse_args()

    run_validation(
        pairs=a.pairs,
        test_frac=a.test_frac,
        n_windows=a.windows,
        n_paths=a.paths,
        block=a.block,
        seed=a.seed,
        cost_stress=a.stress,
        refresh=a.refresh,
        hist_size=a.hist_size,
        write_report=not a.no_report
    )


if __name__ == "__main__":
    main()
