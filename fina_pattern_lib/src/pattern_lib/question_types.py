from __future__ import annotations

import re

from .base import PatternResult, pattern


_QUESTION_TYPE_RULES = [
    ("qt_forecast", r"\b(forecast|project|guidance|expected|estimate next)\b"),
    ("qt_ranking", r"\b(top|bottom|rank|highest|lowest)\b"),
    ("qt_scenario", r"\b(what if|assuming|scenario|sensitivity)\b"),
    ("qt_narrative", r"\b(why|explain|describe|what drove|reason|discuss)\b"),
    ("qt_threshold", r"\b(healthy|high|low|strong|weak|adequate|reasonable)\b"),
    ("qt_ratio", r"\b(margin|ratio|return on|turnover|per share|yield|coverage)\b"),
    ("qt_comparison", r"\b(compare|versus|vs\.?|compared to|relative to)\b"),
    ("qt_trend", r"\b(trend|grow|growth|increase|decrease|change over)\b"),
    ("qt_multi_hop", r"\b(and|both|combined|total of).*\b(and|plus)\b"),
    ("qt_yes_no", r"^\s*(did|does|is|are|was|were|has|have)\b"),
]


@pattern("qt_classifier", "Question Type Classifier", "qtype", "Classifies question intent")
def classify_question_type(question: str) -> PatternResult:
    q = (question or "").lower()
    if re.search(r"^\s*(did|does|is|are|was|were|has|have)\b", q):
        return PatternResult(pattern_id="qt_yes_no", matched=True, value="qt_yes_no", confidence=0.8, span=q[:80])
    for pid, regex in _QUESTION_TYPE_RULES:
        if re.search(regex, q):
            return PatternResult(pattern_id=pid, matched=True, value=pid, confidence=0.75, span=q[:80])
    return PatternResult(pattern_id="qt_extraction", matched=True, value="qt_extraction", confidence=0.5)
