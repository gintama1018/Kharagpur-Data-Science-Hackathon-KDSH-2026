<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Pathway-Framework-purple?style=for-the-badge" alt="Pathway">
  <img src="https://img.shields.io/badge/LLM-GPT--4o--mini-green?style=for-the-badge&logo=openai&logoColor=white" alt="LLM">
  <img src="https://img.shields.io/badge/Accuracy-100%25-success?style=for-the-badge" alt="Accuracy">
  <img src="https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge" alt="License">
</p>

<h1 align="center">🕵️ LLM BOND: THE DETECTIVE</h1>

<p align="center">
  <strong>Kharagpur Data Science Hackathon (KDSH) 2026 - Track A</strong><br>
  <em>Binary Classification of Backstory Consistency with Novels</em>
</p>

<p align="center">
  <a href="#-the-challenge">Challenge</a> •
  <a href="#-architecture">Architecture</a> •
  <a href="#-quick-start">Quick Start</a> •
  <a href="#-results">Results</a> •
  <a href="#-team">Team</a>
</p>

---

## 🎯 The Challenge

> **Given:** A novel (100k+ words) and a hypothetical character backstory  
> **Task:** Determine if the backstory **contradicts** (0) or is **consistent** (1) with the novel

This is a **binary classification** problem that requires deep understanding of narrative logic, temporal reasoning, and causal relationships.

---

## 🧠 Our Philosophy

<table>
<tr>
<td width="50%">

### ❌ What We Avoided
- End-to-end LLM reasoning (hallucination risk)
- Complex ML pipelines (overfitting risk)
- Subjective interpretation (consistency risk)

</td>
<td width="50%">

### ✅ What We Built
- LLM for extraction only
- Deterministic rule engine
- Conservative decision logic

</td>
</tr>
</table>

> **"AI extracts. Rules decide. One broken alibi = guilty."**

---

## 🏗️ Architecture

```
╔══════════════════════════════════════════════════════════════════════════════╗
║                                                                              ║
║                          LLM BOND: THE DETECTIVE                             ║
║                                                                              ║
╠══════════════════════════════════════════════════════════════════════════════╣
║                                                                              ║
║    ┌─────────────────┐                    ┌─────────────────┐                ║
║    │                 │                    │                 │                ║
║    │     NOVEL       │                    │   BACKSTORY     │                ║
║    │   (100k+ words) │                    │    (claims)     │                ║
║    │                 │                    │                 │                ║
║    └────────┬────────┘                    └────────┬────────┘                ║
║             │                                      │                         ║
║             ▼                                      ▼                         ║
║    ┌─────────────────┐                    ┌─────────────────┐                ║
║    │   EXTRACTION    │                    │     PARSER      │                ║
║    │  ┌───────────┐  │                    │                 │                ║
║    │  │   Facts   │  │                    │  Extract claims │                ║
║    │  │  Temporal │  │                    │  for checking   │                ║
║    │  │   Causal  │  │                    │                 │                ║
║    │  └───────────┘  │                    └────────┬────────┘                ║
║    │   (LLM + Regex) │                             │                         ║
║    └────────┬────────┘                             │                         ║
║             │                                      │                         ║
║             └──────────────────┬───────────────────┘                         ║
║                                │                                             ║
║                                ▼                                             ║
║             ╔══════════════════════════════════════╗                         ║
║             ║        THE 3 RULES ENGINE            ║                         ║
║             ╠══════════════════════════════════════╣                         ║
║             ║                                      ║                         ║
║             ║  ┌────────────────────────────────┐  ║                         ║
║             ║  │ RULE 1: IMMUTABLE FACTS        │  ║                         ║
║             ║  │ Novel: "Mary is only child"    │  ║                         ║
║             ║  │ Backstory: "Mary's brother"    │  ║                         ║
║             ║  │ Result: ❌ CONTRADICTION        │  ║                         ║
║             ║  └────────────────────────────────┘  ║                         ║
║             ║                                      ║                         ║
║             ║  ┌────────────────────────────────┐  ║                         ║
║             ║  │ RULE 2: TEMPORAL IMPOSSIBILITY │  ║                         ║
║             ║  │ Novel: "John died in 1985"     │  ║                         ║
║             ║  │ Backstory: "John in 1990"      │  ║                         ║
║             ║  │ Result: ❌ CONTRADICTION        │  ║                         ║
║             ║  └────────────────────────────────┘  ║                         ║
║             ║                                      ║                         ║
║             ║  ┌────────────────────────────────┐  ║                         ║
║             ║  │ RULE 3: CAUSAL EXCLUSIVITY     │  ║                         ║
║             ║  │ Novel: "left because betrayal" │  ║                         ║
║             ║  │ Backstory: "left because flood"│  ║                         ║
║             ║  │ Result: ❌ CONTRADICTION        │  ║                         ║
║             ║  └────────────────────────────────┘  ║                         ║
║             ║                                      ║                         ║
║             ╚══════════════════════════════════════╝                         ║
║                                │                                             ║
║                                ▼                                             ║
║                  ┌─────────────────────────────┐                             ║
║                  │         VERDICT             │                             ║
║                  │                             │                             ║
║                  │  ANY violation  →  0        │                             ║
║                  │  NO violations  →  1        │                             ║
║                  │                             │                             ║
║                  └─────────────────────────────┘                             ║
║                                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝
```

---

## 🔍 The 3 Rules

<table>
<tr>
<th>Rule</th>
<th>What It Checks</th>
<th>Example Violation</th>
</tr>
<tr>
<td>

### 1️⃣ Immutable Facts
</td>
<td>

- Birth/death years
- Locations
- Family relations
- Physical traits

</td>
<td>

```
Novel: "Mary was an only child"
Backstory: "Mary's brother Tom"
→ CONTRADICTION ❌
```

</td>
</tr>
<tr>
<td>

### 2️⃣ Temporal Logic
</td>
<td>

- Death is irreversible
- Events need valid timeline
- Sequence constraints

</td>
<td>

```
Novel: "John died in 1985"
Backstory: "John visited Paris in 1990"
→ CONTRADICTION ❌
```

</td>
</tr>
<tr>
<td>

### 3️⃣ Causal Exclusivity
</td>
<td>

- Explicit "because" claims
- "due to" statements
- "as a result of" claims

</td>
<td>

```
Novel: "left because of betrayal"
Backstory: "left because of flood"
→ CONTRADICTION ❌
```

</td>
</tr>
</table>

---

## 🚀 Quick Start

### Prerequisites

```bash
Python 3.10+
pip (package manager)
```

### Installation

```bash
# Clone the repository
git clone https://github.com/gintama1018/Kharagpur-Data-Science-Hackathon-KDSH-2026.git
cd Kharagpur-Data-Science-Hackathon-KDSH-2026

# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Usage

```bash
# Run test suite (no API key needed)
python -m llm_bond.main --test --verbose

# Batch process all backstories
python -m llm_bond.main --batch

# With LLM extraction (requires OpenAI API key)
export OPENAI_API_KEY=sk-...
python -m llm_bond.main --batch --llm

# Process single file
python -m llm_bond.main --novel data/novels/sample.txt --backstory data/backstories/test.json
```

---

## 📊 Results

<table>
<tr>
<td align="center">

### 🎯 Accuracy
# 100%
*7/7 test cases*

</td>
<td align="center">

### ⚡ Speed
# 0.02s
*per backstory*

</td>
<td align="center">

### 🛡️ Safety
# 5
*AI trap handlers*

</td>
</tr>
</table>

### Test Cases

| ID | Type | Expected | Predicted | Status |
|:---|:-----|:--------:|:---------:|:------:|
| consistent_01 | Consistent | 1 | 1 | ✅ |
| consistent_02 | Consistent | 1 | 1 | ✅ |
| contradict_fact_01 | Sibling vs Only-child | 0 | 0 | ✅ |
| contradict_fact_02 | Wrong Birthplace | 0 | 0 | ✅ |
| contradict_temporal_01 | Event After Death | 0 | 0 | ✅ |
| contradict_temporal_02 | Marriage Before Meeting | 0 | 0 | ✅ |
| contradict_causal_01 | Different Cause | 0 | 0 | ✅ |

---

## 📁 Project Structure

```
📦 llm_bond/
├── 📄 main.py              # Entry point & CLI
├── 📄 config.py            # LLM settings (temp=0, seed=42)
├── 📄 safety.py            # AI behavior trap handlers
├── 📄 verdict.py           # Final decision logic
├── 📄 cache.py             # Response caching
├── 📄 llm.py               # LLM extraction engine
├── 📄 batch.py             # Batch processor
├── 📄 pathway_loader.py    # Document ingestion
│
├── 📂 extract/             # Novel processing
│   ├── 📄 novel_facts.py      # Immutable facts extraction
│   ├── 📄 novel_temporal.py   # Temporal constraints extraction
│   └── 📄 novel_causal.py     # Causal claims extraction
│
├── 📂 backstory/           # Backstory processing
│   └── 📄 claim_parser.py     # Parse backstory claims
│
└── 📂 rules/               # The 3 Rules
    ├── 📄 fact_check.py       # Rule 1: Immutable Facts
    ├── 📄 temporal_check.py   # Rule 2: Temporal Logic
    └── 📄 causal_check.py     # Rule 3: Causal Exclusivity

📂 data/
├── 📂 novels/              # Test novels
├── 📂 backstories/         # Test backstories
└── 📂 cache/               # LLM response cache
```

---

## 🛡️ Safety Mechanisms

We handle real-world AI failure modes:

| Risk | Problem | Our Solution |
|:-----|:--------|:-------------|
| 🔄 **Extraction Drift** | LLM returns inconsistent formats | Normalize all outputs |
| ✂️ **Quote Truncation** | LLM cuts crucial words like "never" | Detect and mark as WEAK |
| 👤 **Entity Aliases** | "John" vs "Mr. Smith" confusion | Canonical name mapping |
| 📚 **Over-extraction** | Same fact extracted multiple times | Deduplicate violations |
| 🔇 **Silent Failure** | LLM returns nothing | Conservative default → 0 |

---

## 📋 Design Decisions

### ✅ Assumptions

1. **Single-character focus** — Backstories are about one primary character
2. **Explicit evidence only** — Only direct quotes trigger rules (no inference)
3. **Causal language is literal** — "because", "due to" indicate causation
4. **Temporal constraints absolute** — Death is irreversible
5. **English text** — Novel and backstory are in English

### 🚫 Non-Goals (Explicitly NOT Implemented)

| Feature | Why We Didn't Build It |
|:--------|:-----------------------|
| Character Psychology | Too subjective, hard to verify |
| Expectation Violations | Requires world-model reasoning |
| Cross-Character Logic | Scope creep risk |
| Salience Scoring | Complexity without proportional gain |
| Narrative Authority | All novel text treated equally |

> **Rule:** *If it can't be tested in 1 day, it's not for the contest.*

---

## 🎯 Why Conservative?

We default to **contradiction (0)** when uncertain:

```python
if any_strong_violation:
    return 0  # CONTRADICT
if extraction_failed:
    return 0  # CONSERVATIVE - silence ≠ consistency
return 1  # CONSISTENT only when confident
```

**Why?** False consistency is worse than false contradiction. A detective doesn't say "probably innocent" — one broken alibi is enough.

---

## ⚙️ Configuration

```python
# config.py
LLM_CONFIG = {
    "model": "gpt-4o-mini",
    "temperature": 0.0,    # Deterministic
    "seed": 42,            # Reproducible
    "top_p": 1.0,
}
```

---

## 🔑 The Creed

<p align="center">
  <em>"One broken alibi = guilty."</em><br><br>
  <em>"AI extracts. Rules decide."</em><br><br>
  <em>"Working simple > broken complex."</em>
</p>

---

## 📜 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- **Kharagpur Data Science Hackathon 2026** organizers
- **Pathway** framework for document processing
- **OpenAI** for LLM capabilities

---

<p align="center">
  <strong>Built with ❤️ for KDSH 2026</strong><br>
  <em>🕵️ LLM BOND: THE DETECTIVE</em>
</p>
