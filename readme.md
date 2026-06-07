<div align="center">

# 🧠 fina-pattern-lib

### Deterministic Financial Question Intelligence for AI Agents

<p align="center">
  <strong>The Pattern Routing Brain Behind FinBench</strong>
</p>

<p align="center">
  Understand Questions • Resolve Context • Detect Modifiers • Route Intelligently
</p>

<br>

<img src="assets/fina-pattern-lib-banner.png" width="100%" alt="fina-pattern-lib Banner">

<br>

![PyPI](https://img.shields.io/pypi/v/fina-pattern-lib?style=for-the-badge)
![Python](https://img.shields.io/pypi/pyversions/fina-pattern-lib?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)
![FinBench](https://img.shields.io/badge/Built%20For-FinBench-blue?style=for-the-badge)
![Deterministic](https://img.shields.io/badge/Engine-Deterministic-success?style=for-the-badge)

</div>

---

# 🚀 Overview

`fina-pattern-lib` is a deterministic NLP and financial question understanding engine designed specifically for financial AI systems, multi-agent workflows, RAG pipelines, SEC filing analysis, and enterprise finance applications.

Unlike traditional systems that immediately send user questions to an LLM, `fina-pattern-lib` acts as an intelligence layer that understands the question first.

It determines:

- What type of question is being asked
- Which modifiers change the answer
- Which periods are referenced
- Which entities are involved
- Whether calculations are required
- Whether LLM reasoning is needed
- Whether table rows are potential decoys

This enables faster, cheaper, more explainable, and more reliable financial AI systems.

---

# 🎯 Why This Library Exists

Financial questions often appear simple but contain hidden complexity.

Example:

```text
What was revenue in FY2024?
```

Simple extraction.

---

```text
What was revenue growth excluding FX impacts in FY2024?
```

Requires:

- Trend detection
- Revenue identification
- FX modifier recognition
- Fiscal year resolution

---

```text
Did operating margin improve compared to FY2023?
```

Requires:

- Comparison logic
- Multi-period understanding
- Computation path routing

Most systems leave this entirely to an LLM.

fina-pattern-lib performs these steps deterministically.

---

# 🏗 Architecture

```text
┌────────────────────┐
│ User Question      │
└──────────┬─────────┘
           │
           ▼
┌────────────────────┐
│ fina-pattern-lib   │
└──────────┬─────────┘
           │
           ├── Intent Classification
           ├── Modifier Detection
           ├── Period Resolution
           ├── Entity Resolution
           ├── Unit Parsing
           ├── Anti-Pattern Checks
           │
           ▼
┌────────────────────┐
│ Routing Decision   │
└──────────┬─────────┘
           │
    ┌──────┼──────┐
    ▼      ▼      ▼
 Extract Compute Narrative
 Agent   Agent     Agent
    │      │       │
    └──────┴───────┘
           │
           ▼
    Final Answer
```

---

# ✨ Features

## 📊 Question Type Classification

Detects more than a dozen financial question categories.

Supported categories include:

| Category | Example |
|-----------|-----------|
| Direct Extraction | Revenue in FY2024 |
| Ratio / Metric | Gross Margin |
| Trend Analysis | Revenue Growth |
| Comparison | Compare FY2024 vs FY2023 |
| Multi-Hop | Revenue Growth vs Margin Change |
| Ranking | Top Performing Segment |
| Contribution | Segment Contribution |
| Forecast | Expected Revenue |
| Scenario | What If Analysis |
| Risk | Risk Exposure |
| Narrative | Why Did Revenue Decline |
| Threshold | Above 20% Margin? |
| Bridge | Waterfall Analysis |

Outputs:

```python
{
  "question_type": "trend",
  "confidence": 0.94,
  "alternatives": [...]
}
```

---

## 🔍 Modifier Detection

Captures answer-changing instructions.

Examples:

```text
excluding
including
net of
per share
YoY
CAGR
constant currency
FX neutral
annualized
run-rate
pro forma
GAAP
non-GAAP
```

Example:

```text
Revenue excluding FX impacts
```

Modifier:

```json
["excluding_fx"]
```

---

## 📅 Period Resolution

Understands:

- FY2024
- FY23
- Q1 2024
- Q4
- H1
- H2
- TTM
- LTM
- YTD
- QoQ
- MoM
- Since 2020
- Prior Year
- Forward Year

Example:

```json
{
  "period": "FY2024",
  "period_id": "fiscal_year"
}
```

---

## 🏢 Entity Resolution

Extracts:

- Companies
- Business Segments
- Regions
- Product Lines
- Business Units
- Tickers
- Currency References

Example:

```text
What was AWS operating income in FY2024?
```

Output:

```json
{
  "company": "Amazon",
  "segment": "AWS"
}
```

---

## ⚠️ Anti-Pattern Detection

One of the most important features.

Financial tables contain many misleading rows.

Example:

```text
Revenue
Revenue Growth %
Revenue Per Share
Deferred Revenue
Adjusted Revenue
```

A naive extractor may choose the wrong row.

fina-pattern-lib identifies likely decoys before extraction.

Supported detections:

- Deferred Revenue vs Revenue
- Percentage vs Absolute Value
- GAAP vs Non-GAAP
- Per Share vs Consolidated
- Footnote Rows
- Table Subtotals

---

## 💰 Unit Context Parsing

Detects:

- USD
- EUR
- INR
- GBP
- Million
- Billion
- Thousand
- Percent
- Basis Points

Output:

```json
{
  "currency": "USD",
  "scale": "million",
  "metric_unit": "percent"
}
```

---

# ⚡ Installation

## PyPI

```bash
pip install fina-pattern-lib
```

---

## Local Development

```bash
git clone <repo-url>

cd fina-pattern-lib

python -m venv .venv

source .venv/bin/activate

pip install -e .
```

---

# 🚀 Quick Start

```python
from pattern_lib.classify import classify

question = (
    "What was revenue growth excluding FX impacts in FY2024?"
)

result = classify(question)

print(result)
```

Output:

```python
{
  "question_type": "trend",
  "question_type_confidence": 0.94,
  "question_type_band": "high",
  "modifiers": ["excluding_fx"],
  "period": {"label": "FY2024"},
  "entities": {},
  "needs_compute": False,
  "needs_llm": False
}
```

---

# 🔄 FinBench Integration

```python
metadata = classify(question)

if metadata["needs_compute"]:
    route_to_compute_agent()

elif metadata["needs_llm"]:
    route_to_narrative_agent()

else:
    route_to_extraction_agent()
```

---

# 📂 Project Structure

```text
fina-pattern-lib/
│
├── pyproject.toml
├── README.md
│
├── src/
│   └── pattern_lib/
│       ├── classify.py
│       ├── question_types.py
│       ├── modifiers.py
│       ├── periods.py
│       ├── entities.py
│       ├── anti_patterns.py
│       ├── registry.py
│       ├── base.py
│       └── exceptions.py
│
└── tests/
```

---

# 📈 Perfect For

- Financial AI
- Agentic Finance Systems
- SEC Filing Analysis
- Earnings Call Analysis
- Multi-Agent Workflows
- Financial RAG Pipelines
- Research Automation
- Enterprise Finance Applications

---

# 🛣 Roadmap

## v0.2

- More Question Types
- Better Alias Resolution
- Additional Modifier Packs

## v0.3

- Industry-Specific Packs
- Enhanced Decoy Detection
- Sector-Aware Routing

## v1.0

- Enterprise Rule Engine
- Visual Rule Trace
- Native FinBench Integration

---

# 👨‍💻 Author

## Potheesh Vignesh K

Creator of **FinBench**

AI Multi-Agent Business Analyst System

---

# 📜 License

MIT License

---

<div align="center">

## ⭐ If this project helps you, please star the repository.

### Financial AI Needs More Than LLMs.

### It Needs Deterministic Intelligence.

**fina-pattern-lib**

Built for FinBench 🚀

</div>