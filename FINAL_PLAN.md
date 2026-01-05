# 🕵️ LLM BOND: THE DETECTIVE - FINAL PLAN

> **"AI didn't make you over-engineer. Fear of being wrong did."**

---

## 🎯 THE TASK

**Input:** Novel (100k+ words) + Hypothetical backstory  
**Output:** Binary label (0 = contradicts, 1 = consistent)  
**Framework:** Pathway (required)

> **Pathway Role:** Used strictly for document ingestion & chunk retrieval, not reasoning.

---

## 🟢 THE SYSTEM = 3 RULES

```
┌─────────────────────────────────────────────────────────────────┐
│  RULE 1: IMMUTABLE FACTS                                        │
│  ───────────────────────                                        │
│  • Dates, birth years, death/alive status                       │
│  • Locations, names                                             │
│  • Family relations (only-child vs sister exists)               │
│                                                                 │
│  TEST: Backstory says X. Novel says NOT-X. → 0                  │
├─────────────────────────────────────────────────────────────────┤
│  RULE 2: TEMPORAL IMPOSSIBILITY                                 │
│  ─────────────────────────────                                  │
│  • BEFORE: X must precede Y                                     │
│  • AFTER: X must follow Y                                       │
│  • IRREVERSIBLE: Once X happens, cannot undo (death, betrayal)  │
│                                                                 │
│  TEST: Backstory violates temporal constraint. → 0              │
│                                                                 │
│  EXAMPLES:                                                      │
│  • "Character dies in 1920, backstory shows 1925" → INVALID     │
│  • "Trust collapsed, then betrayal happened" → check sequence   │
│  • "Marriage before meeting" → INVALID                          │
├─────────────────────────────────────────────────────────────────┤
│  RULE 3: CAUSAL EXCLUSIVITY                                     │
│  ─────────────────────────                                      │
│  • Novel says "Y happened because of Z"                         │
│  • Backstory says "Y happened because of X"                     │
│                                                                 │
│  TEST: Novel's explicit cause ≠ backstory's cause. → 0          │
│                                                                 │
│  NOTE: If novel provides multiple explicit causes,              │
│        backstory must not contradict ANY of them.               │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  IF NONE FIRE → 1 (CONSISTENT)                                  │
│  IF ANY FIRE  → 0 (CONTRADICT)                                  │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

---

## 📁 PROJECT STRUCTURE

```
llm_bond/
├── main.py              # Entry point
├── config.py            # LLM settings, paths
├── cache.py             # Response caching
├── verdict.py           # Final decision logic
│
├── extract/             # Novel processing
│   ├── novel_facts.py   # Extract immutable facts
│   ├── novel_temporal.py # Extract temporal anchors
│   └── novel_causal.py  # Extract causal claims
│
├── backstory/
│   └── claim_parser.py  # Parse backstory claims
│
└── rules/               # The 3 rules
    ├── fact_check.py    # Rule 1
    ├── temporal_check.py # Rule 2
    └── causal_check.py  # Rule 3

data/
├── novels/
├── backstories/
└── cache/

results.csv
```

**Total: ~12 files. That's it.**

---

## 📅 BUILD ORDER (STRICT)

### DAY 1-2: Rule 1 Only
```
□ Hardcode 1 novel + 3 backstories
□ Manually write extracted facts (NO LLM yet)
□ Implement fact_check.py
□ Output correct 0/1
□ TEST: If this fails → STOP
```

### DAY 3: Rule 2
```
□ Add temporal parsing (regex/heuristics)
□ Implement temporal_check.py
□ Test with 2 fake contradictions
```

### DAY 4: Rule 3
```
□ Implement causal_check.py
□ Match only: "because", "due to", "as a result of"
□ No fancy NLP
```

### DAY 5: Add LLM
```
□ LLM for extraction only
□ Cache every response
□ Temperature = 0
□ Seed = 42
```

### DAY 6+: FREEZE
```
□ Feature freeze
□ Testing only
□ Bug fixes only
□ New ideas → README, not code
```

---

## 🔧 INFRASTRUCTURE

```python
# config.py
LLM_CONFIG = {
    "temperature": 0.0,
    "seed": 42,
}

# verdict.py
def decide(violations):
    if any(violations):
        return 0  # CONTRADICT
    return 1  # CONSISTENT
```

---

## ❌ NOT IMPLEMENTED (Future Work)

These go in README only:
- Character State Machine
- Expectation Violation Test
- Cross-Character Logic
- Salience Scoring
- Full Causal Test (Q1, Q2)
- Narrative Authority Hierarchy
- Confidence Levels (3-tier)

**Rule: If it can't be tested in 1 day → not for contest.**

---

## 🧠 CONFIDENCE MODEL

```
STRONG: Direct quote from novel → can trigger rule
WEAK:   Inferred → IGNORED in decisions
```

No medium. No scoring. No thresholds.

---

## 📊 OUTPUT FORMAT

```csv
story_id,prediction
story_1,1
story_2,0
story_3,1
```

---

## 🛑 FREEZE RULES

1. **When Rule 1, 2, 3 work on sample data → FEATURE FREEZE**
2. **New idea? → Write in README, not in code**
3. **50% time left → Testing only**
4. **25% time left → Bug fixes only**

---

## 🔑 THE CREED

> "One broken alibi = guilty."
> 
> "If unsure → 0."
> 
> "Working simple > broken complex."

---

**Plan complete. Start building.** 🕵️
