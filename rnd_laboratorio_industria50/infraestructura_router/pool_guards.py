import json
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Optional, Tuple

SOFT_BLOCK_PATTERNS = (
    "only try 10 times", "recharge", "topup", "top up",
    "quota exhausted", "allowance is used up", "insufficient",
    "rate limit", "billing", "locked",
)
PERSIST_FILE = Path(r"C:\Users\net42\combo_router\estado_proveedores_persistente.json")

@dataclass
class RouteGuardState:
    cooldown_until: Dict[str, float] = field(default_factory=dict)
    blocked_session: set = field(default_factory=set)
    rpm_windows: Dict[str, List[float]] = field(default_factory=dict)
    rpm_dinamico: Dict[str, float] = field(default_factory=dict)
    tokens_usados: Dict[str, int] = field(default_factory=dict)

class PoolGuards:
    def __init__(self, rpm_caps: Optional[Dict[str, int]] = None):
        self.rpm_caps = rpm_caps or {"100m": 5}
        self.state = RouteGuardState()
        self._cargar_persistente()

    def _cargar_persistente(self):
        if PERSIST_FILE.exists():
            try:
                d = json.loads(PERSIST_FILE.read_text(encoding="utf-8"))
                self.state.blocked_session.update(d.get("blocked", []))
                self.state.rpm_dinamico.update(d.get("rpm_dinamico", {}))
                self.state.tokens_usados.update(d.get("tokens_usados", {}))
            except Exception:
                pass

    def _guardar_persistente(self):
        try:
            PERSIST_FILE.write_text(json.dumps({
                "blocked": sorted(self.state.blocked_session),
                "rpm_dinamico": {k: round(v, 2) for k, v in self.state.rpm_dinamico.items()},
                "tokens_usados": self.state.tokens_usados,
            }, indent=2), encoding="utf-8")
        except Exception:
            pass

    @staticmethod
    def key(provider: str, model: str) -> str:
        return f"{provider}::{model}"

    def is_available(self, provider: str, model: str, now: Optional[float] = None) -> Tuple[bool, str]:
        now = time.monotonic() if now is None else now
        k = self.key(provider, model)
        if k in self.state.blocked_session:
            return False, "QUOTA_EXHAUSTED_LOCKED"
        until = self.state.cooldown_until.get(k, 0.0)
        if now < until:
            return False, f"COOLDOWN({until - now:.1f}s)"

        cap = self.state.rpm_dinamico.get(provider, float(self.rpm_caps.get(provider, 12.0)))
        win = [t for t in self.state.rpm_windows.get(provider, []) if now - t < 60.0]
        self.state.rpm_windows[provider] = win
        if len(win) >= int(cap):
            return False, f"AIMD_RPM_CAP({cap:.1f}/min)"
        return True, "OK"

    def record_dispatch(self, provider: str, now: Optional[float] = None) -> None:
        now = time.monotonic() if now is None else now
        win = [t for t in self.state.rpm_windows.get(provider, []) if now - t < 60.0]
        win.append(now)
        self.state.rpm_windows[provider] = win

    def validate_response(self, provider: str, model: str, status_code: int, raw_body: str) -> Tuple[bool, str]:
        now = time.monotonic()
        k = self.key(provider, model)
        cur_rpm = self.state.rpm_dinamico.get(provider, float(self.rpm_caps.get(provider, 12.0)))

        if status_code in (401, 402, 403):
            self.state.blocked_session.add(k)
            self._guardar_persistente()
            return False, f"LOCKED_QUOTA_{status_code}"
        if status_code == 429:
            self.state.rpm_dinamico[provider] = max(2.0, cur_rpm * 0.5)
            self.state.cooldown_until[k] = now + 45.0
            self._guardar_persistente()
            return False, f"HTTP_429_AIMD_DOWN({self.state.rpm_dinamico[provider]:.1f})"
        if status_code >= 500:
            self.state.cooldown_until[k] = now + 20.0
            return False, f"HTTP_{status_code}"

        try:
            data = json.loads(raw_body)
        except Exception:
            self.state.cooldown_until[k] = now + 15.0
            return False, "INVALID_JSON"

        low = raw_body.lower()
        if any(p in low for p in SOFT_BLOCK_PATTERNS):
            self.state.blocked_session.add(k)
            self._guardar_persistente()
            return False, "SOFT_BLOCK_EXHAUSTED"

        choices = data.get("choices") or []
        if not choices or not (choices[0].get("message") or {}).get("content", "").strip():
            self.state.cooldown_until[k] = now + 10.0
            return False, "EMPTY_CONTENT"

        # Exito: AIMD sube suavemente RPM (+0.5) y registra tokens consumidos
        self.state.rpm_dinamico[provider] = min(60.0, cur_rpm + 0.5)
        tot_tok = int((data.get("usage") or {}).get("total_tokens", 0))
        if tot_tok > 0:
            self.state.tokens_usados[provider] = self.state.tokens_usados.get(provider, 0) + tot_tok
        self._guardar_persistente()
        return True, "OK"

    def record_latency(self, provider: str, model: str, ms: int) -> None:
        k = self.key(provider, model)
        prev = getattr(self, "_lat_ema", {}).get(k, float(ms))
        if not hasattr(self, "_lat_ema"):
            self._lat_ema = {}
        self._lat_ema[k] = round(0.7 * prev + 0.3 * float(ms), 1)

    def oee_score(self, provider: str, model: str) -> float:
        ok, _ = self.is_available(provider, model)
        if not ok:
            return 0.0
        k = self.key(provider, model)
        rpm = self.state.rpm_dinamico.get(provider, float(self.rpm_caps.get(provider, 12.0)))
        lat = getattr(self, "_lat_ema", {}).get(k, 1500.0)
        return round((rpm * 1000.0) / max(200.0, lat), 3)

    def andon_report(self, chains: dict) -> dict:
        now = time.monotonic()
        rutas = {}
        for dept, lista in chains.items():
            for prov, mod in lista:
                k = self.key(prov, mod)
                if k not in rutas:
                    ok, motivo = self.is_available(prov, mod, now)
                    estado = "VERDE_ACTIVO" if ok else ("ROJO_AGOTADO" if "LOCKED" in motivo or "EXHAUSTED" in motivo else "AMARILLO_COOLDOWN")
                    rutas[k] = {
                        "estado": estado,
                        "motivo": motivo,
                        "rpm_aimd": round(self.state.rpm_dinamico.get(prov, float(self.rpm_caps.get(prov, 12.0))), 1),
                        "latencia_ema_ms": getattr(self, "_lat_ema", {}).get(k, None),
                        "oee_score": self.oee_score(prov, mod),
                    }
        return {
            "status": "ANDON_ONLINE",
            "tokens_por_proveedor": self.state.tokens_usados,
            "bloqueados_permanentes": sorted(self.state.blocked_session),
            "rutas": rutas,
        }
