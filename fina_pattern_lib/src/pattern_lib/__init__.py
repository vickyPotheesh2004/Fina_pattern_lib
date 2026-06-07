from .anti_patterns import is_decoy
from .base import PatternResult, RUNTIME_PATTERN_REGISTRY, pattern
from .classify import classify, classify_question_type, detect_modifiers, resolve_period
from .registry import DOMAINS, all_patterns, count_summary

PATTERN_REGISTRY = RUNTIME_PATTERN_REGISTRY

__all__ = [
    "DOMAINS",
    "all_patterns",
    "count_summary",
    "PatternResult",
    "PATTERN_REGISTRY",
    "classify",
    "classify_question_type",
    "detect_modifiers",
    "resolve_period",
    "is_decoy",
    "pattern",
]
