from __future__ import annotations

import re
from typing import List

from .base import PatternResult, pattern


_SEGMENTS = ("cloud", "consumer", "enterprise", "healthcare", "automotive", "banking")
_REGIONS = ("north america", "emea", "apac", "europe", "india", "china")
_BUSINESS_UNITS = ("payments", "insurance", "retail", "logistics", "software")
_PRODUCT_LINES = ("iphone", "azure", "office", "search", "ads")


@pattern("ent_company", "Company Name", "entity", "Detect company token")
def detect_company(question: str) -> PatternResult:
    q = question or ""
    m = re.search(r"\b([A-Z][A-Za-z0-9&.\-]*(?:\s+[A-Z][A-Za-z0-9&.\-]*){0,3})'?s\b", q)
    if m:
        return PatternResult("ent_company", True, m.group(1), m.group(0), 0.75)
    return PatternResult("ent_company", False)


@pattern("ent_segment", "Business Segment", "entity", "Detect known business segments")
def detect_segment(question: str) -> PatternResult:
    q = (question or "").lower()
    for seg in _SEGMENTS:
        if seg in q:
            return PatternResult("ent_segment", True, seg, seg, 0.7)
    return PatternResult("ent_segment", False)


@pattern("ent_consolidated", "Consolidated", "entity", "Consolidated-level prompt")
def detect_consolidated(question: str) -> PatternResult:
    q = (question or "").lower()
    markers = ("consolidated", "overall company", "total company")
    for mark in markers:
        if mark in q:
            return PatternResult("ent_consolidated", True, "consolidated", mark, 0.7)
    return PatternResult("ent_consolidated", False)


@pattern("ent_geography", "Geography", "entity", "Detect region/country qualifiers")
def detect_geography(question: str) -> PatternResult:
    q = (question or "").lower()
    for region in _REGIONS:
        if region in q:
            return PatternResult("ent_geography", True, region, region, 0.7)
    return PatternResult("ent_geography", False)


def resolve_entities(question: str) -> List[PatternResult]:
    q = (question or "").lower()
    currency = PatternResult("ent_currency", True, "usd", "usd", 0.7) if " usd" in f" {q}" else PatternResult("ent_currency", False)
    if not currency.matched:
        for ccy in ("eur", "inr", "gbp"):
            if f" {ccy}" in f" {q}":
                currency = PatternResult("ent_currency", True, ccy, ccy, 0.7)
                break
    bu = PatternResult("ent_business_unit", False)
    for unit in _BUSINESS_UNITS:
        if unit in q:
            bu = PatternResult("ent_business_unit", True, unit, unit, 0.68)
            break
    pl = PatternResult("ent_product_line", False)
    for prod in _PRODUCT_LINES:
        if prod in q:
            pl = PatternResult("ent_product_line", True, prod, prod, 0.68)
            break
    return [
        detect_company(question),
        detect_segment(question),
        detect_consolidated(question),
        detect_geography(question),
        currency,
        bu,
        pl,
    ]
