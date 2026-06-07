from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, Optional


@dataclass
class PatternResult:
    pattern_id: str
    matched: bool = False
    value: Any = None
    span: str = ""
    confidence: float = 0.0
    meta: Dict[str, Any] = field(default_factory=dict)
    error: Optional[str] = None


RUNTIME_PATTERN_REGISTRY: Dict[str, Dict[str, Any]] = {}


def pattern(pid: str, name: str, group: str, description: str = ""):
    def _wrap(fn):
        RUNTIME_PATTERN_REGISTRY[pid] = {
            "fn": fn,
            "name": name,
            "group": group,
            "description": description,
            "inputs": list(fn.__code__.co_varnames[: fn.__code__.co_argcount]),
        }
        return fn

    return _wrap
