from __future__ import annotations

from typing import Dict

from .anti_patterns import is_decoy
from .entities import resolve_entities
from .modifiers import detect_modifiers
from .periods import resolve_period
from .question_types import classify_question_type


def classify(question: str) -> Dict:
    question_type = classify_question_type(question)
    modifiers = detect_modifiers(question)
    period = resolve_period(question)
    entities = [r for r in resolve_entities(question) if r.matched]
    return {
        "question_type": question_type.value,
        "modifiers": [m.value for m in modifiers],
        "period": period.value if period.matched else "",
        "entities": {e.pattern_id: e.value for e in entities},
        "needs_compute": question_type.value in ("qt_ratio", "qt_multi_hop"),
        "needs_llm": question_type.value in ("qt_narrative", "qt_threshold"),
    }


__all__ = ["classify", "classify_question_type", "detect_modifiers", "resolve_period", "is_decoy"]
