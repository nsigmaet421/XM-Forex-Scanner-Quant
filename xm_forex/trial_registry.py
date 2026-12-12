import json
import numpy as np
from pathlib import Path
from datetime import datetime


class TrialRegistry:
    def __init__(self, path="data/trials.json"):
        self.path = Path(path)
        self.data = {"trials": [], "version": 1}
        if self.path.exists():
            try:
                self.data = json.loads(self.path.read_text(encoding="utf-8"))
            except Exception:
                pass

    def register(self, name, config, returns, notes=""):
        arr = np.asarray(returns, dtype=float)
        arr = arr[np.isfinite(arr)]
        if len(arr) < 2:
            return
        mu = float(np.mean(arr))
        sd = float(np.std(arr, ddof=1))
        sr = mu / sd if sd > 0 else 0.0
        self.data["trials"].append({
            "name": str(name),
            "config": config if isinstance(config, dict) else {"raw": str(config)},
            "n": int(len(arr)),
            "mean": mu,
            "std": sd,
            "sharpe": sr,
            "ts": datetime.utcnow().isoformat(),
            "notes": str(notes),
        })
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text(json.dumps(self.data, indent=2), encoding="utf-8")

    def sharpes(self):
        return [t["sharpe"] for t in self.data["trials"] if t.get("n", 0) >= 2]

