from __future__ import annotations

import re

from .base import PatternResult, pattern


@pattern("period_resolver", "Period Resolver", "period", "Resolves explicit or implied period")
def resolve_period(question: str) -> PatternResult:
    q = question or ""
    range_match = re.search(r"\b(20\d{2})\s*(?:to|\-)\s*(20\d{2})\b", q, re.IGNORECASE)
    if range_match:
        return PatternResult("period_range", True, f"{range_match.group(1)}-{range_match.group(2)}", range_match.group(0), 0.85)

    half_match = re.search(r"\b(H[12])\b|\b(first|second)\s+half\b", q, re.IGNORECASE)
    if half_match:
        if half_match.group(1):
            half = half_match.group(1).upper()
        else:
            half = "H1" if half_match.group(2).lower() == "first" else "H2"
        return PatternResult("period_half", True, half, half_match.group(0), 0.84)

    cal_match = re.search(r"\bCY\s?(20\d{2})\b|\bcalendar\s+year\s+(20\d{2})\b", q, re.IGNORECASE)
    if cal_match:
        year = next(g for g in cal_match.groups() if g)
        return PatternResult("period_calendar", True, f"CY{year}", cal_match.group(0), 0.84)

    as_of_match = re.search(r"\bas of\s+([A-Za-z]{3,9}\s+\d{1,2},?\s+20\d{2}|20\d{2}-\d{2}-\d{2})\b", q, re.IGNORECASE)
    if as_of_match:
        return PatternResult("period_as_of", True, as_of_match.group(1), as_of_match.group(0), 0.82)

    fy_match = re.search(r"\bFY\s?(\d{4})\b|\bfiscal\s?(\d{4})\b|\b(20\d{2})\b", q, re.IGNORECASE)
    if fy_match:
        year = next(g for g in fy_match.groups() if g)
        return PatternResult("period_fy", True, f"FY{year}", fy_match.group(0), 0.9)

    q_match = re.search(r"\bQ([1-4])\b|\b(first|second|third|fourth)\s+quarter\b", q, re.IGNORECASE)
    if q_match:
        if q_match.group(1):
            qtr = f"Q{q_match.group(1)}"
        else:
            map_q = {"first": "Q1", "second": "Q2", "third": "Q3", "fourth": "Q4"}
            qtr = map_q[q_match.group(2).lower()]
        return PatternResult("period_quarter", True, qtr, q_match.group(0), 0.85)

    if re.search(r"\bttm\b|trailing twelve", q, re.IGNORECASE):
        return PatternResult("period_ttm", True, "TTM", "ttm", 0.8)

    if re.search(r"\b(latest|most recent)\b", q, re.IGNORECASE):
        return PatternResult("period_latest", True, "latest", "latest", 0.7)

    return PatternResult("period_fy", False, "", "", 0.0)
