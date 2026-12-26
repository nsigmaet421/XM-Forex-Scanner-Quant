import json
import time
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple

SOFT_BLOCK_PATTERNS = (
    "only try 10 times",
    "recharge",
    "topup",
    "top up",
    "quota exhausted",
    "allowance is used up",
    "insufficient",
    "rate limit",
    "billing",
)

@dataclass
class RouteGuardState:
    cooldown_until: Dict[str, float] = field(default_factory=dict)
    blocked_session: set = field(default_factory=set)
    rpm_windows: Dict[str, List[float]] = field(default_factory=dict)

class PoolGuards:
    def __init__(self, rpm_caps: Optional[Dict[str, int]] = None):
        # 100m en plan Free queda acotado a 5 RPM para evitar 429
        self.rpm_caps = rpm_caps or {"100m": 5}
        self.state = RouteGuardState()

    @staticmethod
    def key(provider: str, model: str) -> str:
        return f"{provider}::{model}"

    def is_available(self, provider: str, model: str, now: Optional[float] = None) -> Tuple[bool, str]:
        now = time.monotonic() if now is None else now
        k = self.key(provider, model)
        if k in self.state.blocked_session:
            return False, "SESSION_BLOCKED"
        until = self.state.cooldown_until.get(k, 0.0)
        if now < until:
            return False, f"COOLDOWN({until - now:.1f}s)"

        cap = self.rpm_caps.get(provider)
        if cap:
            win = [t for t in self.state.rpm_windows.get(provider, []) if now - t < 60.0]
            self.state.rpm_windows[provider] = win
            if len(win) >= cap:
                return False, f"RPM_CAP({cap}/min)"
        return True, "OK"

    def record_dispatch(self, provider: str, now: Optional[float] = None) -> None:
        now = time.monotonic() if now is None else now
        if provider in self.rpm_caps:
            win = [t for t in self.state.rpm_windows.get(provider, []) if now - t < 60.0]
            win.append(now)
            self.state.rpm_windows[provider] = win

    def validate_response(self, provider: str, model: str, status_code: int, raw_body: str) -> Tuple[bool, str]:
        now = time.monotonic()
        k = self.key(provider, model)

        if status_code in (401, 403):
            self.state.blocked_session.add(k)
            return False, f"AUTH_BLOCK_{status_code}"
        if status_code == 402:
            self.state.blocked_session.add(k)
            return False, "QUOTA_402"
        if status_code == 429:
            self.state.cooldown_until[k] = now + 45.0
            return False, "HTTP_429"
        if status_code >= 500:
            self.state.cooldown_until[k] = now + 20.0
            return False, f"HTTP_{status_code}"

        try:
            data = json.loads(raw_body)
        except Exception:
            self.state.cooldown_until[k] = now + 15.0
            return False, "INVALID_JSON"

        msg = ((data.get("choices") or [{}])[0].get("message") or {})
        content = (msg.get("content") or "").strip()
        low = content.lower()

        if any(p in low for p in SOFT_BLOCK_PATTERNS):
            self.state.blocked_session.add(k)
            return False, "SOFT_QUOTA_BLOCK"
        if not content:
            self.state.cooldown_until[k] = now + 20.0
            return False, "EMPTY_CONTENT"
        return True, "OK"
