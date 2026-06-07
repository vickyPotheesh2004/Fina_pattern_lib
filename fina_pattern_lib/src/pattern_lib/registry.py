"""
registry.py — fina-pattern-lib
Pattern registry for FinBench pattern_lib.
Each entry: (id, name, group, description, inputs)
~50 patterns sized to FinanceBench question types.
"""

DOMAINS = {}

DOMAINS["G01_question_types"] = {
    "title": "Question Type Taxonomy",
    "module": "question_types",
    "patterns": [
        ("qt_extraction", "Direct Extraction", "qtype", "Asks for a single value verbatim", "question"),
        ("qt_ratio", "Ratio / Metric", "qtype", "Asks for a computed ratio", "question"),
        ("qt_multi_hop", "Multi-Hop", "qtype", "Needs 2+ values from different places", "question"),
        ("qt_comparison", "Comparison", "qtype", "Compares 2 periods/entities", "question"),
        ("qt_trend", "Trend", "qtype", "Asks direction/change over time", "question"),
        ("qt_yes_no", "Yes/No", "qtype", "Boolean question", "question"),
        ("qt_narrative", "Narrative", "qtype", "Asks why/explain — no single number", "question"),
        ("qt_threshold", "Threshold Judgment", "qtype", "'is X healthy/high/low' — interpretation", "question"),
        ("qt_forecast", "Forecast", "qtype", "Asks projection or forward estimate", "question"),
        ("qt_ranking", "Ranking", "qtype", "Asks top/bottom ordering across entities", "question"),
        ("qt_scenario", "Scenario", "qtype", "What-if sensitivity with changed assumptions", "question"),
    ],
}

DOMAINS["G02_modifiers"] = {
    "title": "Answer-Changing Modifiers",
    "module": "modifiers",
    "patterns": [
        ("mod_excluding", "Excluding", "modifier", "'excluding X' — subtract a component", "question"),
        ("mod_including", "Including", "modifier", "'including X' — add a component", "question"),
        ("mod_assuming", "Assuming", "modifier", "hypothetical condition", "question"),
        ("mod_approx", "Approximately", "modifier", "rounding tolerance allowed", "question"),
        ("mod_multiple", "Multiple (2x)", "modifier", "'2x', 'half of', 'twice'", "question"),
        ("mod_between", "Between", "modifier", "range / difference of two periods", "question"),
        ("mod_per_share", "Per Share", "modifier", "divide by share count", "question"),
        ("mod_yoy", "Year-over-Year", "modifier", "compare to prior year", "question"),
        ("mod_cagr", "CAGR", "modifier", "compound annual growth over N years", "question"),
        ("mod_average", "Average", "modifier", "mean of multiple periods", "question"),
        ("mod_net_of", "Net of", "modifier", "after deducting", "question"),
        ("mod_as_pct_of", "As % of", "modifier", "express as percentage of base", "question"),
        ("mod_constant_currency", "Constant Currency", "modifier", "FX-neutral basis", "question"),
        ("mod_annualized", "Annualized", "modifier", "convert shorter period to annualized", "question"),
        ("mod_run_rate", "Run-rate", "modifier", "current pace extrapolated", "question"),
        ("mod_fx_neutral", "FX Neutral", "modifier", "exclude foreign exchange impact", "question"),
    ],
}

DOMAINS["G03_periods"] = {
    "title": "Period Resolution",
    "module": "periods",
    "patterns": [
        ("period_fy", "Fiscal Year", "period", "FY2022 / fiscal 2022 / year ended", "question"),
        ("period_quarter", "Quarter", "period", "Q1-Q4 / first quarter", "question"),
        ("period_ttm", "TTM", "period", "trailing twelve months", "question"),
        ("period_range", "Period Range", "period", "2020 to 2022", "question"),
        ("period_latest", "Latest/Most Recent", "period", "most recent / latest year", "question"),
        ("period_half", "Half Year", "period", "H1/H2 or first half", "question"),
        ("period_calendar", "Calendar Year", "period", "CY2022 / calendar year", "question"),
        ("period_as_of", "As Of Date", "period", "as of specific date", "question"),
    ],
}

DOMAINS["G04_entities"] = {
    "title": "Entity & Segment",
    "module": "entities",
    "patterns": [
        ("ent_company", "Company Name", "entity", "detect company mentioned", "question"),
        ("ent_segment", "Business Segment", "entity", "detect segment name", "question"),
        ("ent_consolidated", "Consolidated", "entity", "consolidated vs segment-level", "question"),
        ("ent_geography", "Geography", "entity", "region/country breakdown", "question"),
        ("ent_currency", "Currency Context", "entity", "USD/EUR/in local currency context", "question"),
        ("ent_business_unit", "Business Unit", "entity", "named operating unit", "question"),
        ("ent_product_line", "Product Line", "entity", "product line qualifier", "question"),
    ],
}

DOMAINS["G05_anti_patterns"] = {
    "title": "Decoy Anti-Patterns",
    "module": "anti_patterns",
    "patterns": [
        ("anti_activities", "Activities Decoy", "anti", "'revenue-generating activities' is NOT revenue", "row_header"),
        ("anti_deferred", "Deferred Decoy", "anti", "'deferred revenue' is NOT revenue", "row_header"),
        ("anti_per_share", "Per-Share Decoy", "anti", "'net income per share' is NOT net income", "row_header"),
        ("anti_pct_of", "Percentage Decoy", "anti", "'as a % of' rows are not the base value", "row_header"),
        ("anti_disaggregation", "Disaggregation Decoy", "anti", "segment breakdown rows vs total", "row_header"),
        ("anti_note_ref", "Note Reference Decoy", "anti", "footnote/page numbers parsed as values", "row_header"),
        ("anti_growth_rate", "Growth-Rate Decoy", "anti", "growth % rows are not absolute values", "row_header"),
        ("anti_adjusted_non_gaap", "Adjusted/Non-GAAP Decoy", "anti", "adjusted labels may not match requested GAAP metric", "row_header"),
    ],
}


def all_patterns():
    out = []
    for d in DOMAINS.values():
        out.extend(d["patterns"])
    return out


def count_summary():
    return {k: len(v["patterns"]) for k, v in DOMAINS.items()}
