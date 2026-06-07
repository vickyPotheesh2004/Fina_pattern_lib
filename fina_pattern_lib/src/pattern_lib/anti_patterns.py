from __future__ import annotations

from .base import pattern


ANTI_DECOYS = [
    "revenue-generating",
    "revenue generating",
    "deferred revenue",
    "revenue recognition",
    "unearned revenue",
    "per share",
    "as a % of",
    "as a percentage of",
    "disaggregation",
    "by segment",
    "activities",
    "note ",
    "see note",
    "growth rate",
    "non-gaap",
    "adjusted",
]


@pattern("anti_catalog", "Anti Pattern Catalog", "anti", "Detect known decoy row headers")
def is_decoy(row_header: str) -> bool:
    value = (row_header or "").lower()
    return any(marker in value for marker in ANTI_DECOYS)
