from __future__ import annotations

from typing import List

from .base import PatternResult, pattern


_MODIFIERS = {
    "mod_excluding": ["excluding", "except", "without", "ex-"],
    "mod_including": ["including", "inclusive of"],
    "mod_assuming": ["assuming", "if we assume"],
    "mod_approx": ["approximately", "about", "roughly", "around"],
    "mod_multiple": ["2x", "twice", "double", "half of", "triple"],
    "mod_between": ["between", "difference between", "from", "to"],
    "mod_per_share": ["per share", "per diluted", "eps"],
    "mod_yoy": ["year over year", "yoy", "year-over-year", "from the prior year"],
    "mod_cagr": ["cagr", "compound annual", "compounded"],
    "mod_average": ["average", "mean", "avg"],
    "mod_net_of": ["net of", "after deducting"],
    "mod_as_pct_of": ["as a percentage of", "as a % of", "as percent of"],
    "mod_constant_currency": ["constant currency", "cc basis"],
    "mod_annualized": ["annualized", "annualised"],
    "mod_run_rate": ["run-rate", "run rate"],
    "mod_fx_neutral": ["fx neutral", "foreign exchange neutral", "currency neutral"],
}


@pattern("mods_detector", "Modifier Detector", "modifier", "Detects side-word modifiers")
def detect_modifiers(question: str) -> List[PatternResult]:
    q = (question or "").lower()
    hits = []
    for pid, keywords in _MODIFIERS.items():
        for kw in keywords:
            if kw in q:
                hits.append(PatternResult(pattern_id=pid, matched=True, value=kw, span=kw, confidence=0.8))
                break
    return hits
