# 🕵️ LLM BOND: THE DETECTIVE - Architecture Plan v3.0 (FINAL)

## ⚠️ CRITICAL LESSON

> **"AI didn't make you over-engineer. Fear of being wrong did."**

The system has been trimmed to **3 rules only**. Everything else is documentation.

---

## � OVER-ENGINEERING AUDIT (HONEST SELF-ASSESSMENT)

> **"Elegance in contests = fewer rules, stronger guarantees."**
> **"If the system needs more than 3 independent explanations to justify a contradiction, it is probably overthinking."**

### THE REAL GOAL (Reframe)

```
┌─────────────────────────────────────────────────────────────────┐
│              WHAT THE CONTEST IS ACTUALLY ASKING                │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ❌ NOT: "Can you formally verify literature like a PhD?"       │
│                                                                 │
│  ✅ IS:  "Can you reliably catch when a backstory CLEARLY       │
│          contradicts a novel?"                                  │
│                                                                 │
│  THE CORRECT BAR:                                               │
│  ─────────────────────────────────────────────────────────────  │
│  • Clear contradictions caught                                  │
│  • Few false positives                                          │
│  • Explainable logic                                            │
│  • System that doesn't collapse under pressure                  │
│                                                                 │
│  ANYTHING BEYOND THAT IS LUXURY, NOT REQUIREMENT.               │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

### FINAL CUT LIST (No Exceptions)

| Feature | Status | Reason |
|---------|--------|--------|
| **Character State Machine** | ❌ CUT | Hard NLP, not hackathon logic. README mention only. |
| **Full Constraint Graph** | 🔪 DOWNGRADE | It's a fact index, not a narrative brain. |
| **Salience Scoring (4-factor)** | ❌ CUT | Too subjective. Binary "quoted? yes/no" only. |
| **Expectation Violation** | ❌ CUT from CSV | Never touches output. Analysis only. |
| **Cross-Character Checks** | ❌ CUT from decisions | Rationale text only. Never decides. |
| **Full Causal Test (Q1+Q2)** | ❌ CUT | Only Q3 (exclusivity) remains. |
| **Vows, Traumas, Relationships** | ❌ CUT | Not needed for contest correctness. |
| **Confidence Levels (3-tier)** | ❌ CUT | Binary only: STRONG (quoted) or WEAK (ignored). |

---

## 🟢 THE ENTIRE SYSTEM = 3 RULES

```
┌─────────────────────────────────────────────────────────────────┐
│              RULE A: IMMUTABLE FACTS                            │
├─────────────────────────────────────────────────────────────────┤
│  What counts: Dates, Events, Names, Physical states             │
│  Test: Backstory says X. Novel says NOT-X. → 0                  │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│              RULE B: TEMPORAL IMPOSSIBILITY                     │
├─────────────────────────────────────────────────────────────────┤
│  Three operators: BEFORE, AFTER, IRREVERSIBLE                   │
│  Test: Backstory violates temporal constraint. → 0              │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│              RULE C: EXPLICIT CAUSAL CONFLICT                   │
├─────────────────────────────────────────────────────────────────┤
│  Test: Novel says "because X", Backstory says "because Z" → 0   │
└─────────────────────────────────────────────────────────────────┘

═══════════════════════════════════════════════════════════════════
IF NONE FIRE → 1 (CONSISTENT)
IF ANY FIRE  → 0 (CONTRADICT)
═══════════════════════════════════════════════════════════════════
```

### FACT INDEX (Not a Narrative Brain)

Store ONLY:
1. **Immutable facts** - dates, names, events, physical states
2. **Temporal anchors** - before/after, irreversible events  
3. **Explicit causal claims** - "because of X" statements

DO NOT store: vows, traumas, relationships, states, transitions, inferences.

### Binary Confidence

- **STRONG**: Direct quote available → can trigger contradiction
- **WEAK**: Inferred/paraphrased → IGNORED in decisions, logged only

---

## 🛠️ SKILL REALIZATION

```
STEP 1: BUILD WITHOUT AI
• Parse text yourself
• Extract dates yourself  
• Compare claims yourself
• Struggle = learning

STEP 2: THEN USE AI
• To refactor, review, optimize
• AI as reviewer, not author

RESULT:
• You'll understand NLP pipelines
• You'll understand why AI lies
• That is internship-level maturity
```

---

## 📚 REFERENCE: DETAILED REASONING

*Everything below explains WHY. Implementation uses ONLY the 3 rules above.*

---

## 🟢 THE WINNING CORE (Contest-Perfect)

```
┌─────────────────────────────────────────────────────────────────┐
│              TRIMMED SYSTEM: 3 RULES + INFRASTRUCTURE           │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ████████████████████████████████████████████████████████████   │
│  █  RULE 1: IMMUTABLE FACTUAL CONTRADICTION                 █   │
│  ████████████████████████████████████████████████████████████   │
│                                                                 │
│  Backstory says X                                               │
│  Novel explicitly says NOT-X                                    │
│  → CONTRADICT (0)                                               │
│                                                                 │
│  Examples:                                                      │
│  • Backstory: "Born in 1990" / Novel: "Born in 1985" → 0        │
│  • Backstory: "Only child" / Novel: "His sister said..." → 0    │
│  • Backstory: "Never left town" / Novel: "Paris years" → 0      │
│                                                                 │
│  ████████████████████████████████████████████████████████████   │
│  █  RULE 2: TEMPORAL IMPOSSIBILITY                          █   │
│  ████████████████████████████████████████████████████████████   │
│                                                                 │
│  Three operators only:                                          │
│  • BEFORE: X must precede Y                                     │
│  • AFTER: X must follow Y                                       │
│  • IRREVERSIBLE: Once X happens, cannot undo                    │
│                                                                 │
│  One violation = CONTRADICT (0)                                 │
│                                                                 │
│  Examples:                                                      │
│  • Backstory: "Trusted father after learning truth"             │
│    Novel: Learning truth destroyed trust (IRREVERSIBLE) → 0     │
│  • Backstory: "Met her in 2010"                                 │
│    Novel: She died in 2008 → 0                                  │
│                                                                 │
│  ████████████████████████████████████████████████████████████   │
│  █  RULE 3: CAUSAL EXCLUSIVITY (Q3 ONLY)                    █   │
│  ████████████████████████████████████████████████████████████   │
│                                                                 │
│  IF:                                                            │
│    Novel EXPLICITLY explains why Y happened (cause Z)           │
│    Backstory gives a DIFFERENT reason (cause X)                 │
│  THEN:                                                          │
│    → CONTRADICT (0)                                             │
│                                                                 │
│  Examples:                                                      │
│  • Novel: "His anger came from his father's abuse"              │
│    Backstory: "His anger came from school bullying" → 0         │
│  • Novel: "She became a doctor to honor her mother"             │
│    Backstory: "She became a doctor for money" → 0               │
│                                                                 │
│  NOTE: We do NOT test necessity (Q1) or sufficiency (Q2).       │
│  Those require counterfactual reasoning = too fragile.          │
│                                                                 │
│  ════════════════════════════════════════════════════════════   │
│  IF NONE OF THE 3 RULES FIRE → CONSISTENT (1)                   │
│  ════════════════════════════════════════════════════════════   │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

### COLLAPSED CONSTRAINT TYPES (3 Only)

```
┌─────────────────────────────────────────────────────────────────┐
│              3 CONSTRAINT TYPES (NO MORE)                       │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  TYPE 1: IMMUTABLE FACTS                                        │
│  ─────────────────────────────────────────                      │
│  • Dates, names, places, events                                 │
│  • Physical realities (left-handed, eye color)                  │
│  • Things that cannot change retroactively                      │
│                                                                 │
│  TYPE 2: LOCKED COMMITMENTS                                     │
│  ─────────────────────────────────────────                      │
│  • Explicit vows stated in novel                                │
│  • Irreversible actions (deaths, betrayals)                     │
│  • Point-of-no-return events                                    │
│                                                                 │
│  TYPE 3: EXPLICIT CAUSAL CLAIMS                                 │
│  ─────────────────────────────────────────                      │
│  • Novel-stated causes for behaviors                            │
│  • Narrator-explained motivations                               │
│  • "Because of X, Y happened" statements                        │
│                                                                 │
│  ════════════════════════════════════════════════════════════   │
│  EVERYTHING ELSE = SOFT CONTEXT, NOT LOGIC                      │
│  (Logged for rationale, never decides)                          │
│  ════════════════════════════════════════════════════════════   │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

### SIMPLIFIED CONFIDENCE (Binary Only)

```
┌─────────────────────────────────────────────────────────────────┐
│              BINARY CONFIDENCE (No Scoring)                     │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  OLD (Over-engineered):                                         │
│  • HIGH / MEDIUM / LOW confidence                               │
│  • 4-factor salience scoring                                    │
│  • Evidence count thresholds                                    │
│                                                                 │
│  NEW (Contest-safe):                                            │
│  ─────────────────────────────────────────────────────────────  │
│                                                                 │
│  STRONG CONSTRAINT:                                             │
│  • Explicitly stated in novel (direct quote available)          │
│  • OR repeated/emphasized multiple times                        │
│  → CAN trigger contradiction                                    │
│                                                                 │
│  WEAK CONSTRAINT:                                               │
│  • Implied or inferred                                          │
│  • Single mention                                               │
│  • No direct quote                                              │
│  → LOGGED ONLY, never decides                                   │
│                                                                 │
│  RULE: No quote? No conviction.                                 │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

---

## 🎯 JUDGE POV (Why This Wins)

```
┌─────────────────────────────────────────────────────────────────┐
│              WHAT JUDGES SUBCONSCIOUSLY ASK                     │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  "Would I trust this system?"                                   │
│  → YES. It only acts on clear evidence.                         │
│                                                                 │
│  "Does it know when NOT to decide?"                             │
│  → YES. Weak constraints never trigger.                         │
│                                                                 │
│  "Is this honest or pretending to be omniscient?"               │
│  → HONEST. It admits its limits.                                │
│                                                                 │
│  "Can I understand why it made this decision?"                  │
│  → YES. 3 rules. That's it.                                     │
│                                                                 │
│  ════════════════════════════════════════════════════════════   │
│  TRIMMED VERSION SCORES HIGHER ON TRUST.                        │
│  ════════════════════════════════════════════════════════════   │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

---

## 📚 REFERENCE: ORIGINAL FAILURE ZONE FIXES

*The sections below document the full reasoning. Implementation uses the TRIMMED CORE above.*

---

## �🔴 FAILURE ZONE FIXES

### FIX 1: Global Constraint Memory (Not Just Retrieval)

**Problem:** Vector retrieval finds *similar* text, not *logically connected* constraints.
- Chapter 2 vow + Chapter 47 violation → never retrieved together → false "consistent"

**Solution: Constraint Graph Database**

```
┌─────────────────────────────────────────────────────────────────┐
│                   CONSTRAINT GRAPH (Not Vector Store)           │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│   [VOW: "never betray family"]                                  │
│         │                                                       │
│         ├──→ ESTABLISHED: Chapter 2, Line 847                   │
│         ├──→ REINFORCED: Chapter 15, Line 3421                  │
│         ├──→ TESTED: Chapter 31 (resisted temptation)           │
│         └──→ STATUS: ACTIVE | VIOLATED | RELEASED               │
│                                                                 │
│   [RELATIONSHIP: "fears authority figures"]                     │
│         │                                                       │
│         ├──→ ORIGIN: Chapter 4, abusive teacher scene           │
│         ├──→ MANIFESTATIONS: [Ch7, Ch12, Ch28...]               │
│         └──→ RESOLUTION: NONE | Chapter X (explicit healing)   │
│                                                                 │
│   [FACT: "character is left-handed"]                           │
│         │                                                       │
│         ├──→ ESTABLISHED: Chapter 1, Line 23                    │
│         └──→ TYPE: IMMUTABLE (physical trait)                   │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

**Implementation:**
- Pre-process entire novel into **Constraint Extraction Pass**
- Build graph of: VOWS, FACTS, RELATIONSHIPS, TRAUMAS, RULES
- Each constraint has: `status`, `evidence_locations`, `type` (mutable/immutable)
- Backstory claims are **tested against the graph**, not against retrieved snippets

---

### FIX 1.5: Constraint Confidence Levels (Garbage-In Prevention)

**Problem:** Constraint extraction is LLM-driven. If the graph is wrong, everything downstream is "perfectly useless."

**Solution: Confidence Tagging + Threshold Gates**

```
┌─────────────────────────────────────────────────────────────────┐
│              CONSTRAINT CONFIDENCE PROTOCOL                     │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  Every extracted constraint MUST include:                       │
│                                                                 │
│  1. CONFIDENCE LEVEL:                                           │
│     ├── HIGH: Explicit statement, multiple reinforcements       │
│     ├── MEDIUM: Clear implication, single strong passage        │
│     └── LOW: Inference, metaphor interpretation, ambiguous      │
│                                                                 │
│  2. EVIDENCE COUNT:                                             │
│     └── Number of independent passages supporting this          │
│                                                                 │
│  3. EXTRACTION METHOD:                                          │
│     ├── DIRECT_QUOTE: Verbatim from text                        │
│     ├── PARAPHRASE: Rephrased from text                         │
│     └── INFERENCE: Derived from context                         │
│                                                                 │
│  GATING RULES:                                                  │
│  ─────────────────────────────────────────────────────────────  │
│  • Only HIGH-confidence constraints can trigger LEVEL 0         │
│  • MEDIUM-confidence triggers LEVEL 1 at most                   │
│  • LOW-confidence is logged but NEVER triggers violations       │
│                                                                 │
│  This prevents:                                                 │
│  ✗ Hallucinated vows                                            │
│  ✗ Over-interpreted metaphors                                   │
│  ✗ False "immutables" from single ambiguous lines               │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

```python
class Constraint:
    def __init__(self, content, constraint_type):
        self.content = content
        self.type = constraint_type
        self.confidence = None  # HIGH / MEDIUM / LOW
        self.evidence_count = 0
        self.evidence_passages = []
        self.extraction_method = None  # DIRECT_QUOTE / PARAPHRASE / INFERENCE
        
    def can_trigger_level_0(self):
        """Only HIGH confidence can cause instant-fail"""
        return self.confidence == "HIGH" and self.evidence_count >= 2
    
    def can_trigger_level_1(self):
        """MEDIUM or HIGH can cause soft violations"""
        return self.confidence in ["HIGH", "MEDIUM"]
    
    def is_actionable(self):
        """LOW confidence is logged only, never acted upon"""
        return self.confidence != "LOW"
```

---

### FIX 1.6: Narrative Authority Rule (Unreliable Narrator Protection)

**Problem:** The plan assumes "Novel = absolute truth." But literature includes:
- Unreliable narrators
- Characters who lie
- Misinformation inside the story

**Solution: Authority Hierarchy**

```
┌─────────────────────────────────────────────────────────────────┐
│                NARRATIVE AUTHORITY HIERARCHY                    │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  TIER 1: IMMUTABLE FACTS (Can trigger Level 0)                  │
│  ─────────────────────────────────────────────                  │
│  • Directly observed events (not character claims)              │
│  • Externally validated facts (multiple perspectives agree)     │
│  • Physical/environmental facts (settings, objects)             │
│  • Repeatedly reinforced across chapters                        │
│                                                                 │
│  TIER 2: PROBABLE FACTS (Can trigger Level 1)                   │
│  ─────────────────────────────────────────────                  │
│  • Single-source observations                                   │
│  • Character statements corroborated by behavior                │
│  • Narrator claims (if narrator is reliable)                    │
│                                                                 │
│  TIER 3: CLAIMS (Logged only, no violations)                    │
│  ─────────────────────────────────────────────                  │
│  • Character self-reports                                       │
│  • First-person beliefs                                         │
│  • Uncorroborated statements                                    │
│  • Metaphors, dreams, hypotheticals                             │
│                                                                 │
│  RULE: First-person beliefs ≠ facts                             │
│  RULE: Character speech ≠ truth unless validated                │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

**Example Application:**
- Narrator says "John was born in 1985" → TIER 1 if omniscient narrator
- Character says "I never loved her" → TIER 3 (may be lying)
- Multiple characters remember same event → TIER 1
- Single character's memory → TIER 2 at best

---

### FIX 2: Formal Temporal Logic (Not Timeline Summaries)

**Problem:** Declared "Temporal Analyzer" but no enforcement mechanism.

**Solution: Temporal Constraint Language (TCL)**

```python
# FORMAL TEMPORAL CONSTRAINTS
class TemporalConstraint:
    BEFORE = "must_occur_before"      # X must precede Y
    AFTER = "must_occur_after"        # X must follow Y  
    IRREVERSIBLE = "point_of_no_return"  # Once X, never undo
    SIMULTANEOUS = "co_occurrence"    # X and Y together
    EXCLUSIVE = "mutual_exclusion"    # X xor Y, never both

# Example constraints extracted from novel:
constraints = [
    TemporalConstraint(
        event_a="character learns truth about father",
        event_b="character trusts father completely",
        relation=BEFORE,  # If A happened, B cannot happen after
        violation_type="HARD"  # One violation = contradiction
    ),
    TemporalConstraint(
        event="character kills antagonist", 
        relation=IRREVERSIBLE,
        implication="antagonist cannot appear alive later"
    )
]
```

**Backstory Testing:**
1. Extract temporal claims from backstory
2. Map to formal constraints
3. Check: Does backstory violate any BEFORE/AFTER/IRREVERSIBLE rules?
4. **One temporal violation = CONTRADICTION (no averaging)**

---

### FIX 3: Counterfactual Causal Testing (Not Pattern Matching)

**Problem:** AI sees `trauma → anger` and assumes causation.

**Solution: Three-Question Causal Test**

For every causal claim in backstory:

```
┌─────────────────────────────────────────────────────────────────┐
│              CAUSAL CLAIM: "Trauma X caused behavior Y"         │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  QUESTION 1: NECESSITY                                          │
│  "Could Y have occurred WITHOUT X?"                             │
│  → Search novel for alternative explanations for Y              │
│  → If alternatives exist, X is NOT necessary                    │
│                                                                 │
│  QUESTION 2: SUFFICIENCY                                        │
│  "Given X, must Y always follow?"                               │
│  → Search for cases where X occurred but NOT Y                  │
│  → If found, X is NOT sufficient                                │
│                                                                 │
│  QUESTION 3: EXCLUSIVITY                                        │
│  "Does the novel propose a DIFFERENT cause for Y?"              │
│  → If novel explicitly states cause Z for Y                     │
│  → Backstory cause X is CONTRADICTED                            │
│                                                                 │
│  VERDICT:                                                       │
│  - All 3 pass → CONSISTENT                                      │
│  - Q3 fails → HARD CONTRADICTION                                │
│  - Q1 or Q2 fails → WEAK (flag for review, not auto-fail)       │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

**Key Insight:** The novel is the **ground truth**. If the novel proposes a cause, backstory cannot overwrite it.

---

### FIX 4: Character State Machine (No Unjustified Drift)

**Problem:** AI allows characters to "mature" without textual evidence.

**Solution: Explicit State Transitions Required**

```python
class CharacterStateMachine:
    """
    Character traits can ONLY change if:
    1. Novel explicitly shows a TRIGGER event
    2. Novel shows INTERNAL CONFLICT during transition
    3. Novel shows NEW BEHAVIOR after transition
    
    Without all 3, trait is LOCKED.
    """
    
    def __init__(self, character_name):
        self.traits = {}  # trait -> (value, lock_status, evidence)
        
    def establish_trait(self, trait, value, evidence_location):
        self.traits[trait] = {
            "value": value,
            "status": "LOCKED",  # Default: cannot change
            "established_at": evidence_location,
            "transitions": []
        }
    
    def attempt_transition(self, trait, new_value, backstory_claim):
        """
        Backstory claims trait changed. 
        Search novel for valid transition.
        """
        # Search for: trigger + conflict + new_behavior
        transition_evidence = self.find_transition_in_novel(trait)
        
        if transition_evidence is None:
            return {
                "allowed": False,
                "reason": f"No transition evidence for {trait}",
                "verdict": "CONTRADICTION"
            }
        
        return {"allowed": True, "evidence": transition_evidence}
```

**Rule:** If backstory implies a character belief that contradicts novel behavior, and no transition is shown, it's a **HARD CONTRADICTION**.

---

### FIX 5: Hard-Fail Logic (Not Confidence Averaging)

**Problem:** Evidence aggregation treats logic as math.

**Solution: Hierarchical Verdict System**

```
┌─────────────────────────────────────────────────────────────────┐
│                    VERDICT HIERARCHY                            │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  LEVEL 0: HARD CONTRADICTION (instant fail)                     │
│  ─────────────────────────────────────────                      │
│  • Explicit factual conflict (dates, names, events)             │
│  • Temporal impossibility                                       │
│  • Novel provides DIFFERENT cause for same effect               │
│  • Immutable trait violated                                     │
│                                                                 │
│  → ONE Level 0 = PREDICT 0 (Contradict)                         │
│  → No amount of Level 1/2 support can override                  │
│                                                                 │
│  LEVEL 1: SOFT CONTRADICTION (weighs heavily)                   │
│  ─────────────────────────────────────────                      │
│  • Unexplained character state change                           │
│  • Implausible coincidence required                             │
│  • Missing expected consequence                                 │
│                                                                 │
│  → 2+ Level 1 = likely PREDICT 0                                │
│                                                                 │
│  LEVEL 2: NEUTRAL / COMPATIBLE                                  │
│  ─────────────────────────────────────────                      │
│  • No conflict found                                            │
│  • Backstory fills gaps plausibly                               │
│                                                                 │
│  → Only matters if no Level 0 or Level 1 issues                 │
│                                                                 │
│  LEVEL 3: SUPPORTING EVIDENCE                                   │
│  ─────────────────────────────────────────                      │
│  • Novel hints align with backstory                             │
│  • Character behavior explained by backstory                    │
│                                                                 │
│  → Nice to have, but cannot override contradictions             │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘

FINAL DECISION LOGIC (NOT averaging):

if any(level_0_issues):
    return CONTRADICT (0)
elif count(level_1_issues) >= 2:
    return CONTRADICT (0)
elif count(level_1_issues) == 1:
    return CONTRADICT (0) if severity == HIGH else REVIEW
else:
    return CONSISTENT (1)
```

---

### FIX 6: Deterministic Pipeline (Reproducibility Guarantee)

**Problem:** LLMs are stochastic. Same input → different outputs → disqualification.

**Solution: Multi-Layer Determinism**

```python
class DeterministicPipeline:
    """
    Ensure identical inputs ALWAYS produce identical outputs.
    """
    
    def __init__(self):
        # 1. Fixed random seeds everywhere
        self.seed = 42
        random.seed(self.seed)
        np.random.seed(self.seed)
        
        # 2. LLM temperature = 0 (greedy decoding)
        self.llm_config = {
            "temperature": 0.0,
            "top_p": 1.0,
            "seed": self.seed  # If API supports
        }
        
        # 3. Cache ALL LLM responses
        self.response_cache = {}
        
        # 4. Hash inputs for cache keys
        self.hasher = hashlib.sha256
        
    def call_llm(self, prompt):
        cache_key = self.hasher(prompt.encode()).hexdigest()
        
        if cache_key in self.response_cache:
            return self.response_cache[cache_key]
        
        response = self.llm_client.generate(
            prompt, 
            **self.llm_config
        )
        
        self.response_cache[cache_key] = response
        self.save_cache()  # Persist for reproducibility
        
        return response
    
    def generate_audit_trail(self, story_id):
        """
        For every prediction, log:
        - All constraints extracted
        - All claims tested
        - All evidence retrieved
        - All LLM calls made
        - Decision path
        """
        return self.audit_log[story_id]
```

**Guarantees:**
- Run twice → same output
- Judges can verify decision path
- No "confident but wrong" black boxes

---

### FIX 7: Operational Hardening

**Problem:** No rate limiting, caching, cost control.

**Solution: Production-Grade Safeguards**

```python
class OperationalGuards:
    def __init__(self):
        # Rate limiting
        self.max_llm_calls_per_story = 50
        self.max_retrieval_calls_per_story = 200
        
        # Cost tracking
        self.token_budget_per_story = 100_000
        self.tokens_used = 0
        
        # Caching (aggressive)
        self.embedding_cache = {}  # Novel chunks → embeddings
        self.constraint_cache = {}  # Novel → extracted constraints
        self.llm_cache = {}  # Prompt → response
        
        # Deduplication
        self.processed_queries = set()
        
    def check_budget(self):
        if self.tokens_used > self.token_budget_per_story:
            raise BudgetExceeded("Token limit reached")
    
    def deduplicate_query(self, query):
        query_hash = hash(query)
        if query_hash in self.processed_queries:
            return self.get_cached_result(query_hash)
        self.processed_queries.add(query_hash)
        return None  # Proceed with query
    
    def precompute_novel_analysis(self, novel_path):
        """
        One-time heavy processing per novel.
        Results cached for all backstory evaluations.
        """
        if novel_path in self.constraint_cache:
            return self.constraint_cache[novel_path]
        
        # Extract all constraints ONCE
        constraints = self.extract_all_constraints(novel_path)
        self.constraint_cache[novel_path] = constraints
        return constraints
```

---

### FIX 8: Constraint Salience Scoring (Not Just Confidence)

**Problem:** Long novels generate hundreds/thousands of constraints. Weak-but-HIGH-confidence constraints stack up. Minor constraints crowd out major ones. System may correctly extract constraints but overweight trivial ones.

**Solution: Salience Gating (Narrative Importance)**

```
┌─────────────────────────────────────────────────────────────────┐
│              CONSTRAINT SALIENCE SCORING                        │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  Every constraint is scored on FOUR salience factors:           │
│                                                                 │
│  1. CONSEQUENTIALITY                                            │
│     → Does this constraint affect future character choices?     │
│     → Would violating it change the story trajectory?           │
│                                                                 │
│  2. NARRATIVE RETURN                                            │
│     → Does the narrator revisit this constraint later?          │
│     → Is it referenced in climactic scenes?                     │
│                                                                 │
│  3. RESTRICTIVENESS                                             │
│     → Does this constraint close off possibilities?             │
│     → Does it limit what the character CAN do?                  │
│                                                                 │
│  4. AUTHOR EMPHASIS                                             │
│     → Is this stated dramatically vs. passing mention?          │
│     → Is it central to a chapter or scene?                      │
│                                                                 │
│  SALIENCE LEVELS:                                               │
│  ─────────────────────────────────────────────────────────────  │
│  • HIGH-SALIENCE: 3-4 factors present                           │
│      → Can trigger Level 0 or Level 1 violations                │
│  • MEDIUM-SALIENCE: 2 factors present                           │
│      → Can trigger Level 1 only                                 │
│  • LOW-SALIENCE: 0-1 factors                                    │
│      → Informational only, NEVER triggers violations            │
│                                                                 │
│  RULE: Only SALIENT constraints can convict.                    │
│  Low-salience = noise, not signal.                              │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

```python
class SalienceScorer:
    def score_constraint(self, constraint, novel_context):
        salience_factors = 0
        
        # Factor 1: Consequentiality
        if self.affects_future_choices(constraint, novel_context):
            salience_factors += 1
            
        # Factor 2: Narrative Return
        if self.is_revisited_later(constraint, novel_context):
            salience_factors += 1
            
        # Factor 3: Restrictiveness
        if self.closes_off_possibilities(constraint):
            salience_factors += 1
            
        # Factor 4: Author Emphasis
        if self.has_dramatic_presentation(constraint, novel_context):
            salience_factors += 1
        
        if salience_factors >= 3:
            return "HIGH_SALIENCE"
        elif salience_factors >= 2:
            return "MEDIUM_SALIENCE"
        else:
            return "LOW_SALIENCE"  # Logged but never triggers
    
    def can_trigger_violation(self, constraint, level):
        salience = constraint.salience
        if level == 0:
            return salience == "HIGH_SALIENCE"
        elif level == 1:
            return salience in ["HIGH_SALIENCE", "MEDIUM_SALIENCE"]
        return False
```

**Protection against:** "Technically true, narratively irrelevant" contradictions.

---

### FIX 9: Expectation Violation Test (Negative Evidence)

**Problem:** System handles explicit contradictions well but misses **expected-but-absent events**. In novels, silence matters.

**Example:**
- Backstory: "Character was deeply afraid of water"
- Novel: Dozens of river crossings, no fear mentioned, no overcoming scene
- System says: "No contradiction found"
- Human reader says: "That fear should have shown up at least once"

**Solution: Missing Expected Consequence Check**

```
┌─────────────────────────────────────────────────────────────────┐
│              EXPECTATION VIOLATION TEST                         │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  TRIGGER CONDITIONS:                                            │
│  1. Backstory introduces a STRONG trait/trauma/belief           │
│  2. Novel REPEATEDLY places character in relevant situations    │
│  3. The trait NEVER manifests (no reactions, no mentions)       │
│                                                                 │
│  VERDICT: LEVEL 1 VIOLATION                                     │
│  Label: "Missing Expected Consequence"                          │
│                                                                 │
│  SAFEGUARDS (prevent over-application):                         │
│  ─────────────────────────────────────────────────────────────  │
│  • Trait must be STRONG (not casual preference)                 │
│  • Situations must be RELEVANT (water fear → water scenes)      │
│  • Repetition threshold: 3+ missed opportunities                │
│  • Single occurrence = not enough to flag                       │
│                                                                 │
│  EXAMPLES:                                                      │
│  ─────────────────────────────────────────────────────────────  │
│  ✓ Flag: "Childhood trauma of fire" + 5 fire scenes, no reaction│
│  ✗ Skip: "Disliked coffee" + no coffee scenes in novel          │
│  ✗ Skip: "Fear of heights" + one mountain scene, no mention     │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

```python
class ExpectationViolationTester:
    def test_missing_manifestation(self, backstory_trait, novel_scenes):
        """
        Check if a strong backstory trait should have appeared
        in novel situations but never did.
        """
        # Only test STRONG traits
        if backstory_trait.intensity != "STRONG":
            return None
        
        # Find relevant situations in novel
        relevant_scenes = self.find_relevant_situations(
            backstory_trait, 
            novel_scenes
        )
        
        if len(relevant_scenes) < 3:
            return None  # Not enough opportunities
        
        # Check if trait ever manifested
        manifestations = self.find_trait_manifestations(
            backstory_trait,
            relevant_scenes
        )
        
        if len(manifestations) == 0:
            return Violation(
                level=1,
                type="MISSING_EXPECTED_CONSEQUENCE",
                detail=f"Trait '{backstory_trait.name}' should have appeared "
                       f"in {len(relevant_scenes)} relevant scenes but never did"
            )
        
        return None  # Trait did manifest at least once
```

**Alignment:** This respects "narrative constraints" mentioned in problem statement.

---

### FIX 10: Underspecification Tolerance Rule

**Problem:** Problem statement explicitly says backstories are "intentionally underspecified in some places." System must tolerate gaps, not punish them.

**Critical Rule:**

```
┌─────────────────────────────────────────────────────────────────┐
│              UNDERSPECIFICATION TOLERANCE                       │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ██████████████████████████████████████████████████████████████ │
│  █                                                            █ │
│  █  ABSENCE of a claim in the backstory is NEVER treated      █ │
│  █  as a contradiction UNLESS the backstory EXPLICITLY        █ │
│  █  asserts the OPPOSITE.                                     █ │
│  █                                                            █ │
│  ██████████████████████████████████████████████████████████████ │
│                                                                 │
│  EXAMPLES:                                                      │
│  ─────────────────────────────────────────────────────────────  │
│                                                                 │
│  ✓ ALLOWED (No contradiction):                                  │
│    Backstory: Silent about character's religion                 │
│    Novel: Shows character praying                               │
│    → NOT a contradiction. Backstory didn't claim atheism.       │
│                                                                 │
│  ✗ CONTRADICTION:                                               │
│    Backstory: "Character never believed in any god"             │
│    Novel: Shows character praying sincerely                     │
│    → IS a contradiction. Backstory explicitly denied.           │
│                                                                 │
│  ✓ ALLOWED (No contradiction):                                  │
│    Backstory: Doesn't mention childhood pet                     │
│    Novel: Character mentions beloved childhood dog              │
│    → NOT a contradiction. Backstory was silent.                 │
│                                                                 │
│  IMPLEMENTATION:                                                │
│  Before flagging contradiction, ask:                            │
│  "Did the backstory EXPLICITLY claim otherwise?"                │
│  If NO → Cannot be a contradiction                              │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

```python
class UnderspecificationGuard:
    def is_valid_contradiction(self, novel_fact, backstory):
        """
        Check if backstory actually contradicts the novel fact,
        or if it was simply silent about it.
        """
        # Find explicit backstory claims about this topic
        relevant_claims = self.find_explicit_claims(
            backstory, 
            topic=novel_fact.topic
        )
        
        if len(relevant_claims) == 0:
            # Backstory was SILENT → NOT a contradiction
            return False, "Backstory underspecified on this topic"
        
        # Check if any claim explicitly contradicts
        for claim in relevant_claims:
            if self.directly_contradicts(claim, novel_fact):
                return True, f"Explicit contradiction: {claim}"
        
        return False, "No explicit contradiction found"
```

**Why this matters:** Reviewers may misinterpret strictness as unfairness. This rule is judge-friendly.

---

### FIX 11: Cross-Character Constraint Check

**Problem:** System is strong for single-character consistency but novels involve interdependent arcs. Other characters' established behaviors can block protagonist actions.

**Example:**
- Backstory: Explains why Character A did action X
- Novel: Character B's immutable behavior would have prevented X
- Single-character check: Passes
- Cross-character check: Fails

**Solution: Limited Cross-Character Validation**

```
┌─────────────────────────────────────────────────────────────────┐
│              CROSS-CHARACTER CONSTRAINT CHECK                   │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  SCOPE (Limited to prevent overreach):                          │
│  Only consider other characters when:                           │
│                                                                 │
│  1. They DIRECTLY constrain the protagonist's options           │
│     → Guardian figure who controls access                       │
│     → Antagonist who prevents certain actions                   │
│     → Ally whose cooperation is required                        │
│                                                                 │
│  2. Their behavior is IMMUTABLE or REPEATEDLY REINFORCED        │
│     → Not single mentions, not implied traits                   │
│     → Demonstrated multiple times in novel                      │
│                                                                 │
│  CONSTRAINT TYPES:                                              │
│  ─────────────────────────────────────────────────────────────  │
│  • BLOCKING: Other character would have stopped action          │
│  • ENABLING: Other character's help was required but denied     │
│  • KNOWLEDGE: Other character would have known and reacted      │
│                                                                 │
│  VIOLATION LEVEL: Level 1 (soft contradiction)                  │
│  Rationale: Social causality is interpretive, not absolute      │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

```python
class CrossCharacterChecker:
    def check_social_constraints(self, backstory_claim, character_graph):
        """
        Check if other characters' established behaviors
        would have blocked the backstory claim.
        """
        protagonist = backstory_claim.subject
        action = backstory_claim.action
        
        # Find characters who could constrain this action
        constrainers = self.find_relevant_constrainers(
            protagonist, 
            action, 
            character_graph
        )
        
        violations = []
        for other_char in constrainers:
            # Only check if their behavior is IMMUTABLE or REINFORCED
            if not self.is_established_behavior(other_char):
                continue
            
            # Check if they would have blocked
            if self.would_have_blocked(other_char, action):
                violations.append(Violation(
                    level=1,
                    type="CROSS_CHARACTER_BLOCK",
                    detail=f"{other_char.name}'s established behavior "
                           f"would have prevented '{action}'"
                ))
        
        return violations
```

**Prevents:** Missing obvious social impossibilities while avoiding overreach.

---

### FIX 12: REVIEW Resolution (Explicit Binary Mapping)

**Problem:** Internal system has REVIEW state, but CSV submission must be binary.

**Solution: Explicit Resolution Statement**

```
┌─────────────────────────────────────────────────────────────────┐
│              REVIEW RESOLUTION RULE                             │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ██████████████████████████████████████████████████████████████ │
│  █                                                            █ │
│  █  ALL "REVIEW" OUTCOMES ARE RESOLVED AS CONTRADICT (0)      █ │
│  █  FOR FINAL CSV SUBMISSION.                                 █ │
│  █                                                            █ │
│  ██████████████████████████████████████████████████████████████ │
│                                                                 │
│  INTERNAL USE OF REVIEW:                                        │
│  ─────────────────────────────────────────────────────────────  │
│  • Ablation studies                                             │
│  • Confidence analysis                                          │
│  • Edge case documentation                                      │
│  • Audit trail annotation                                       │
│                                                                 │
│  EXTERNAL OUTPUT:                                               │
│  ─────────────────────────────────────────────────────────────  │
│  • CSV contains only 0 or 1                                     │
│  • REVIEW → 0 (conservative: flag uncertainty as contradiction) │
│  • No third state exists in submission                          │
│                                                                 │
│  RATIONALE:                                                     │
│  ─────────────────────────────────────────────────────────────  │
│  • "When in doubt, doubt the backstory"                         │
│  • Better to flag a possible lie than miss one                  │
│  • Matches detective epistemology                               │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

```python
class VerdictResolver:
    def resolve_for_submission(self, internal_verdict):
        """
        Convert internal verdict to binary for CSV.
        """
        if internal_verdict == "CONSISTENT":
            return 1
        elif internal_verdict in ["CONTRADICT", "REVIEW"]:
            # REVIEW is conservative → treated as contradiction
            return 0
        else:
            raise ValueError(f"Unknown verdict: {internal_verdict}")
    
    def generate_output(self, story_id, internal_verdict, rationale):
        return {
            "story_id": story_id,
            "prediction": self.resolve_for_submission(internal_verdict),
            "internal_verdict": internal_verdict,  # For audit only
            "rationale": rationale
        }
```

**Prevents:** Ambiguity during evaluation. Judges see clean binary output.

---

## 🛡️ SCOPE CONTROL & INTENTIONAL SIMPLIFICATION

> **"We deliberately restrict certain checks (e.g., cross-character, expectation violations) to soft contradictions only, prioritizing correctness over exhaustive modeling."**

This section exists to demonstrate **discipline, not weakness**.

```
┌─────────────────────────────────────────────────────────────────┐
│              SCOPE CONTROL DOCTRINE                             │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  THE TASK: Binary consistency classification                    │
│  NOT: Formal narrative logic verification                       │
│                                                                 │
│  RISK AWARENESS:                                                │
│  ─────────────────────────────────────────────────────────────  │
│  • Spending 80% effort on 20% edge cases = losing strategy      │
│  • Complex bug causing 5 core failures > simple rule that works │
│  • Impressive theory + broken code = 0 points                   │
│                                                                 │
│  PRIORITIZATION:                                                │
│  ─────────────────────────────────────────────────────────────  │
│  • Core correctness FIRST                                       │
│  • Edge case handling SECOND (only if time permits)             │
│  • Cleverness LAST (never at cost of reliability)               │
│                                                                 │
│  JUDGE-SAFE STATEMENT:                                          │
│  ─────────────────────────────────────────────────────────────  │
│  "We intentionally limit scope to ensure reliability.           │
│   Features like cross-character validation and expectation      │
│   violation are treated as soft signals, not hard failures,     │
│   to prevent over-fitting on edge cases."                       │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

---

## 🔒 LLM ABSTENTION RULE (Non-Negotiable)

**Problem:** LLMs still decide what is a vow, trauma, "strong trait", "author emphasis", "relevant situations". They over-detect meaning, dramatize neutral text, and hallucinate "importance."

**Solution: No Quotes = No Conviction**

```
┌─────────────────────────────────────────────────────────────────┐
│              LLM ABSTENTION RULE                                │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ██████████████████████████████████████████████████████████████ │
│  █                                                            █ │
│  █  IF THE LLM CANNOT EXTRACT A CONSTRAINT USING              █ │
│  █  DIRECT_QUOTE EVIDENCE, IT MAY NOT LABEL IT                █ │
│  █  HIGH-CONFIDENCE OR HIGH-SALIENCE.                         █ │
│  █                                                            █ │
│  ██████████████████████████████████████████████████████████████ │
│                                                                 │
│  EXTRACTION METHOD → MAXIMUM ALLOWED LEVEL:                     │
│  ─────────────────────────────────────────────────────────────  │
│  • DIRECT_QUOTE   → HIGH-confidence, HIGH-salience allowed      │
│  • PARAPHRASE     → MEDIUM-confidence max, MEDIUM-salience max  │
│  • INFERENCE      → LOW-confidence only, LOW-salience only      │
│                                                                 │
│  CONSEQUENCE:                                                   │
│  ─────────────────────────────────────────────────────────────  │
│  • No verbatim quote → cannot trigger Level 0 violation         │
│  • Paraphrase at best → Level 1 maximum                         │
│  • Pure inference → logged only, never acted upon               │
│                                                                 │
│  WHY THIS MATTERS:                                              │
│  ─────────────────────────────────────────────────────────────  │
│  • Prevents LLM hallucination of "important" constraints        │
│  • Forces grounding in actual text                              │
│  • Judges will love this restraint                              │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

```python
class LLMAbstentionGuard:
    def validate_constraint_level(self, constraint):
        """
        Enforce: No quotes = No conviction
        """
        method = constraint.extraction_method
        
        if method == "DIRECT_QUOTE":
            # Full power allowed
            return constraint
        
        elif method == "PARAPHRASE":
            # Cap at MEDIUM
            if constraint.confidence == "HIGH":
                constraint.confidence = "MEDIUM"
                constraint.downgrade_reason = "No direct quote available"
            if constraint.salience == "HIGH_SALIENCE":
                constraint.salience = "MEDIUM_SALIENCE"
            return constraint
        
        elif method == "INFERENCE":
            # Force LOW, no action allowed
            constraint.confidence = "LOW"
            constraint.salience = "LOW_SALIENCE"
            constraint.actionable = False
            constraint.downgrade_reason = "Inference only - no textual grounding"
            return constraint
        
        return constraint
```

---

## 🎚️ EXPECTATION VIOLATION SAFETY VALVE

**Problem:** FIX 9 (Expectation Violation Test) can punish stylistic choices. Minimalist novels deliberately avoid internal states. Flagging "missing expected consequence" in such novels is wrong.

**Solution: Style-Aware Disabling**

```
┌─────────────────────────────────────────────────────────────────┐
│              EXPECTATION VIOLATION SAFETY VALVE                 │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  EXPECTATION VIOLATION TEST IS AUTOMATICALLY DISABLED IF:       │
│                                                                 │
│  1. MINIMALIST STYLE DETECTED                                   │
│     → Novel consistently avoids internal monologue              │
│     → Ratio of dialogue to introspection > 5:1                  │
│     → Character emotions rarely stated explicitly               │
│                                                                 │
│  2. EXTERNAL NARRATOR DETECTED                                  │
│     → Narrator only describes observable behavior               │
│     → No access to character thoughts                           │
│     → "Hemingway style" or behaviorist narration                │
│                                                                 │
│  3. GENRE EXCEPTION                                             │
│     → Hardboiled detective fiction                              │
│     → Certain literary fiction styles                           │
│     → Any genre where internals are deliberately withheld       │
│                                                                 │
│  DETECTION METHOD:                                              │
│  ─────────────────────────────────────────────────────────────  │
│  • Sample 10 random chapters                                    │
│  • Count explicit emotion/thought statements                    │
│  • If < 5 per chapter average → DISABLE expectation test        │
│                                                                 │
│  RULE: Never punish an author's stylistic choice.               │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

```python
class StyleDetector:
    def should_disable_expectation_test(self, novel_analysis):
        """
        Check if novel style makes expectation testing inappropriate.
        """
        # Check introspection density
        introspection_ratio = novel_analysis.get_introspection_density()
        if introspection_ratio < 0.05:  # Less than 5% of text
            return True, "Minimalist style - introspection rare"
        
        # Check narrator type
        if novel_analysis.narrator_type == "EXTERNAL_BEHAVIORAL":
            return True, "External narrator - no access to internals"
        
        # Check thought/emotion statement frequency
        avg_per_chapter = novel_analysis.emotion_statements_per_chapter
        if avg_per_chapter < 5:
            return True, "Low emotion density - style choice"
        
        return False, None

class ExpectationViolationTester:
    def test_missing_manifestation(self, backstory_trait, novel_scenes, novel_analysis):
        # SAFETY VALVE: Check if test should be disabled
        disabled, reason = self.style_detector.should_disable_expectation_test(novel_analysis)
        if disabled:
            return None  # Test disabled for this novel
        
        # ... rest of original logic ...
```

---

## 🚧 CROSS-CHARACTER HARD LIMIT

**Problem:** Cross-character constraints are the most dangerous addition. Social causality is messy. Humans disagree on "would have blocked." Too many Level 1 violations from cross-character logic → auto-fail cascade.

**Solution: One Per Story Maximum**

```
┌─────────────────────────────────────────────────────────────────┐
│              CROSS-CHARACTER HARD LIMIT                         │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ██████████████████████████████████████████████████████████████ │
│  █                                                            █ │
│  █  AT MOST ONE CROSS-CHARACTER VIOLATION MAY BE COUNTED      █ │
│  █  PER STORY. ADDITIONAL ONES ARE LOGGED BUT IGNORED.        █ │
│  █                                                            █ │
│  ██████████████████████████████████████████████████████████████ │
│                                                                 │
│  WHY THIS LIMIT:                                                │
│  ─────────────────────────────────────────────────────────────  │
│  • Social causality is interpretive, not deterministic          │
│  • Multiple "would have blocked" claims compound uncertainty    │
│  • Prevents social-logic cascade failures                       │
│  • One strong signal > many weak signals                        │
│                                                                 │
│  SELECTION CRITERIA (if multiple found):                        │
│  ─────────────────────────────────────────────────────────────  │
│  • Use the STRONGEST violation only                             │
│  • Strength = evidence count × salience                         │
│  • Log all others for audit trail                               │
│                                                                 │
│  EXAMPLE:                                                       │
│  ─────────────────────────────────────────────────────────────  │
│  Found 3 cross-character violations:                            │
│  [1] Guardian would have blocked (HIGH evidence)    ← COUNTED   │
│  [2] Sibling would have known (MEDIUM evidence)     ← LOGGED    │
│  [3] Teacher would have intervened (LOW evidence)   ← LOGGED    │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

```python
class CrossCharacterLimiter:
    MAX_COUNTED = 1
    
    def apply_limit(self, cross_char_violations):
        """
        Enforce: At most ONE cross-character violation counts.
        """
        if len(cross_char_violations) == 0:
            return []
        
        # Sort by strength (evidence × salience)
        sorted_violations = sorted(
            cross_char_violations,
            key=lambda v: v.evidence_count * v.salience_score,
            reverse=True
        )
        
        # Take only the strongest
        counted = sorted_violations[:self.MAX_COUNTED]
        logged_only = sorted_violations[self.MAX_COUNTED:]
        
        # Mark logged-only violations
        for v in logged_only:
            v.status = "LOGGED_ONLY"
            v.reason = "Cross-character limit exceeded"
        
        return counted
```

---

## 📊 CONSERVATISM BIAS DISCLOSURE

**For Report (Not Code):**

```
┌─────────────────────────────────────────────────────────────────┐
│              CONSERVATISM BIAS STATEMENT                        │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  Our system is CONSERVATIVE by design.                          │
│                                                                 │
│  DESIGN CHOICE:                                                 │
│  ─────────────────────────────────────────────────────────────  │
│  • Ambiguous cases are treated as contradictions                │
│  • REVIEW → CONTRADICT (0) for submission                       │
│  • "When in doubt, doubt the backstory"                         │
│                                                                 │
│  IMPLICATION:                                                   │
│  ─────────────────────────────────────────────────────────────  │
│  • May produce systematic false negatives                       │
│  • Subtly consistent backstories may be flagged                 │
│  • Precision prioritized over recall for consistency            │
│                                                                 │
│  RATIONALE:                                                     │
│  ─────────────────────────────────────────────────────────────  │
│  • Detective epistemology: guilty until proven innocent         │
│  • Better to flag a possible lie than miss one                  │
│  • Matches problem statement's "consistency verification" frame │
│                                                                 │
│  HONEST DISCLOSURE:                                             │
│  ─────────────────────────────────────────────────────────────  │
│  "We prefer honest bias over silent bias. Judges should         │
│   expect slightly higher false-contradiction rate in exchange   │
│   for very low false-consistency rate."                         │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

---

## 🟢 MINIMUM VIABLE REASONING CORE (MVRC) — FINAL

**This is the ONLY system that gets implemented. Everything else is documentation.**

```
┌─────────────────────────────────────────────────────────────────┐
│              WHAT ACTUALLY GETS BUILT                           │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ████████████████████████████████████████████████████████████   │
│  █  THE SYSTEM = 3 RULES + PLUMBING                         █   │
│  ████████████████████████████████████████████████████████████   │
│                                                                 │
│  RULE 1: Immutable Factual Contradiction                        │
│  RULE 2: Temporal Impossibility (before/after/irreversible)     │
│  RULE 3: Causal Exclusivity (novel's cause ≠ backstory's cause) │
│                                                                 │
│  PLUMBING:                                                      │
│  • Deterministic LLM calls (temp=0, seed=42, cached)            │
│  • Binary CSV output                                            │
│  • Audit trail for reproducibility                              │
│                                                                 │
│  THAT'S IT. NOTHING ELSE IN THE DECISION PATH.                  │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

### IMPLEMENTATION TIERS (Revised)

```
┌─────────────────────────────────────────────────────────────────┐
│              TIER 1: MUST SHIP (The Whole Product)              │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ✅ Constraint extraction (3 types only)                        │
│     • Immutable facts                                           │
│     • Locked commitments                                        │
│     • Explicit causal claims                                    │
│                                                                 │
│  ✅ Backstory claim parsing                                     │
│                                                                 │
│  ✅ 3-rule contradiction testing                                │
│     • Factual mismatch                                          │
│     • Temporal violation                                        │
│     • Causal exclusivity (Q3)                                   │
│                                                                 │
│  ✅ Deterministic pipeline                                      │
│     • LLM caching                                               │
│     • Fixed seeds                                               │
│     • Temperature = 0                                           │
│                                                                 │
│  ✅ Binary verdict (0 or 1)                                     │
│                                                                 │
│  ✅ CSV output                                                  │
│                                                                 │
│  → THIS IS THE ENTIRE DELIVERABLE.                              │
│                                                                 │
├─────────────────────────────────────────────────────────────────┤
│              TIER 2: REPORT ONLY (Not in Decision Path)         │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  📝 Rationale generation (for judges to read)                   │
│  📝 Audit trail export                                          │
│  📝 Confidence annotations (informational)                      │
│                                                                 │
│  → These explain decisions but don't make them.                 │
│                                                                 │
├─────────────────────────────────────────────────────────────────┤
│              TIER 3: DOCUMENTED ONLY (Future Work)              │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  📄 Salience scoring                                            │
│  📄 Expectation violation test                                  │
│  📄 Cross-character checks                                      │
│  📄 Full causal test (Q1, Q2)                                   │
│  📄 Character state machines                                    │
│                                                                 │
│  → Mentioned in report as "analysis tools / future work"        │
│  → NEVER affects CSV output                                     │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

### THE ACTUAL CODE STRUCTURE (Simplified)

```
LLM BOND- THE DETECTIVE/
├── src/
│   ├── __init__.py
│   ├── config.py              # Feature flags, LLM settings
│   ├── main.py                # Entry point
│   │
│   ├── extraction/            # PHASE 1: Novel → Constraints
│   │   ├── __init__.py
│   │   ├── constraint_extractor.py   # Extract 3 types only
│   │   └── backstory_parser.py       # Extract claims
│   │
│   ├── rules/                 # PHASE 2: The 3 Rules
│   │   ├── __init__.py
│   │   ├── factual_rule.py           # Rule 1: Factual mismatch
│   │   ├── temporal_rule.py          # Rule 2: Before/After/Irreversible
│   │   └── causal_rule.py            # Rule 3: Exclusivity only
│   │
│   ├── verdict/               # PHASE 3: Decision
│   │   ├── __init__.py
│   │   └── decider.py                # Any rule fires → 0, else → 1
│   │
│   ├── pipeline/              # Infrastructure
│   │   ├── __init__.py
│   │   ├── llm_client.py             # Deterministic LLM calls
│   │   ├── cache.py                  # Response caching
│   │   └── audit.py                  # Decision logging
│   │
│   └── output/                # Results
│       ├── __init__.py
│       └── csv_writer.py             # Binary CSV output
│
├── data/
│   ├── novels/
│   ├── backstories/
│   └── cache/                 # LLM response cache
│
├── results.csv
├── requirements.txt
└── README.md
```

**File count: ~15 files. That's it.**

---

## ⚠️ COMPLEXITY DISCIPLINE OATH (FINAL)

```
┌─────────────────────────────────────────────────────────────────┐
│              THE BUILDER'S OATH                                 │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  I will NOT:                                                    │
│  ─────────────────────────────────────────────────────────────  │
│  ✗ Add features after Tier 1 is proven stable                   │
│  ✗ Prioritize cleverness over correctness                       │
│  ✗ Ship partially-implemented logic                             │
│  ✗ Trust untested code paths                                    │
│  ✗ Optimize before validating                                   │
│                                                                 │
│  I WILL:                                                        │
│  ─────────────────────────────────────────────────────────────  │
│  ✓ Freeze features when Tier 1 works                            │
│  ✓ Test each tier before enabling next                          │
│  ✓ Accept "good enough" in non-core areas                       │
│  ✓ Disable buggy features rather than debug under pressure      │
│  ✓ Submit working simple > broken complex                       │
│                                                                 │
│  DEADLINE PROTOCOL:                                             │
│  ─────────────────────────────────────────────────────────────  │
│  • 50% time remaining → Freeze Tier 1, start Tier 2             │
│  • 25% time remaining → Freeze all features, test only          │
│  • 10% time remaining → Bug fixes only, no new code             │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

---

## 🏗️ REVISED SYSTEM ARCHITECTURE

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    LLM BOND v2.0: DETECTIVE LOGIC                           │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│  ┌────────────────────────────────────────────────────────────────────────┐ │
│  │ PHASE 1: NOVEL PREPROCESSING (One-time per novel)                     │ │
│  │                                                                        │ │
│  │  Novel.txt ──→ [Constraint Extractor] ──→ CONSTRAINT GRAPH            │ │
│  │              │                                                         │ │
│  │              ├──→ Facts (immutable)                                    │ │
│  │              ├──→ Vows/Commitments (with status)                       │ │
│  │              ├──→ Relationships (with transitions)                     │ │
│  │              ├──→ Temporal Anchors (before/after)                      │ │
│  │              ├──→ Causal Chains (novel's explanations)                 │ │
│  │              └──→ Character State Machines                             │ │
│  │                                                                        │ │
│  └────────────────────────────────────────────────────────────────────────┘ │
│                                      │                                      │
│                                      ▼                                      │
│  ┌────────────────────────────────────────────────────────────────────────┐ │
│  │ PHASE 2: BACKSTORY CLAIM EXTRACTION                                   │ │
│  │                                                                        │ │
│  │  Backstory ──→ [Claim Parser] ──→ STRUCTURED CLAIMS                   │ │
│  │                │                                                       │ │
│  │                ├──→ Factual Claims (testable facts)                    │ │
│  │                ├──→ Temporal Claims (when things happened)             │ │
│  │                ├──→ Causal Claims (X caused Y)                         │ │
│  │                ├──→ Character Claims (traits, beliefs)                 │ │
│  │                └──→ Relationship Claims (connections)                  │ │
│  │                                                                        │ │
│  └────────────────────────────────────────────────────────────────────────┘ │
│                                      │                                      │
│                                      ▼                                      │
│  ┌────────────────────────────────────────────────────────────────────────┐ │
│  │ PHASE 3: CLAIM-BY-CLAIM TESTING (Deterministic)                       │ │
│  │                                                                        │ │
│  │  For each claim:                                                       │ │
│  │  ┌──────────────────────────────────────────────────────────────────┐ │ │
│  │  │ TEST 1: Factual Consistency                                      │ │ │
│  │  │   → Does claim contradict any IMMUTABLE fact in constraint graph?│ │ │
│  │  │   → If YES → LEVEL 0 VIOLATION                                   │ │ │
│  │  └──────────────────────────────────────────────────────────────────┘ │ │
│  │  ┌──────────────────────────────────────────────────────────────────┐ │ │
│  │  │ TEST 2: Temporal Consistency                                     │ │ │
│  │  │   → Does claim violate BEFORE/AFTER/IRREVERSIBLE constraints?    │ │ │
│  │  │   → If YES → LEVEL 0 VIOLATION                                   │ │ │
│  │  └──────────────────────────────────────────────────────────────────┘ │ │
│  │  ┌──────────────────────────────────────────────────────────────────┐ │ │
│  │  │ TEST 3: Causal Consistency (3-Question Test)                     │ │ │
│  │  │   → Is the claim NECESSARY for observed effects?                 │ │ │
│  │  │   → Is the claim SUFFICIENT for observed effects?                │ │ │
│  │  │   → Does novel propose DIFFERENT cause? (EXCLUSIVE)              │ │ │
│  │  │   → If EXCLUSIVE fails → LEVEL 0 VIOLATION                       │ │ │
│  │  └──────────────────────────────────────────────────────────────────┘ │ │
│  │  ┌──────────────────────────────────────────────────────────────────┐ │ │
│  │  │ TEST 4: Character State Consistency                              │ │ │
│  │  │   → Does claim require trait change without transition?          │ │ │
│  │  │   → If no transition evidence → LEVEL 1 VIOLATION                │ │ │
│  │  └──────────────────────────────────────────────────────────────────┘ │ │
│  │                                                                        │ │
│  └────────────────────────────────────────────────────────────────────────┘ │
│                                      │                                      │
│                                      ▼                                      │
│  ┌────────────────────────────────────────────────────────────────────────┐ │
│  │ PHASE 4: HARD-FAIL VERDICT (NOT Averaging)                            │ │
│  │                                                                        │ │
│  │  if any(LEVEL_0_VIOLATIONS):                                          │ │
│  │      VERDICT = 0 (CONTRADICT)                                         │ │
│  │      RATIONALE = "Hard contradiction: {violation_details}"            │ │
│  │                                                                        │ │
│  │  elif count(LEVEL_1_VIOLATIONS) >= 2:                                 │ │
│  │      VERDICT = 0 (CONTRADICT)                                         │ │
│  │      RATIONALE = "Multiple soft contradictions: {...}"                │ │
│  │                                                                        │ │
│  │  elif count(LEVEL_1_VIOLATIONS) == 1 and severity == HIGH:            │ │
│  │      VERDICT = 0 (CONTRADICT)                                         │ │
│  │                                                                        │ │
│  │  else:                                                                 │ │
│  │      VERDICT = 1 (CONSISTENT)                                         │ │
│  │      RATIONALE = "No contradictions found. Supporting evidence: {...}"│ │
│  │                                                                        │ │
│  └────────────────────────────────────────────────────────────────────────┘ │
│                                      │                                      │
│                                      ▼                                      │
│                        OUTPUT: {story_id, prediction, rationale}            │
│                        + AUDIT TRAIL (for reproducibility verification)     │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## 📁 REVISED Project Structure

```
LLM BOND- THE DETECTIVE/
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── main.py
│   │
│   ├── preprocessing/                 # PHASE 1
│   │   ├── __init__.py
│   │   ├── constraint_extractor.py    # Extract facts, vows, relationships
│   │   ├── temporal_parser.py         # Build temporal constraint graph
│   │   ├── causal_chain_builder.py    # Extract novel's causal explanations
│   │   └── character_state_machine.py # Build state machines per character
│   │
│   ├── claim_analysis/                # PHASE 2
│   │   ├── __init__.py
│   │   ├── backstory_parser.py        # Extract structured claims
│   │   ├── claim_classifier.py        # Classify claim types
│   │   └── claim_formalizer.py        # Convert to testable format
│   │
│   ├── testing/                       # PHASE 3
│   │   ├── __init__.py
│   │   ├── factual_tester.py          # Test against immutable facts
│   │   ├── temporal_tester.py         # Test temporal constraints
│   │   ├── causal_tester.py           # 3-question causal test
│   │   ├── character_tester.py        # State machine validation
│   │   └── violation_classifier.py    # Classify violation levels
│   │
│   ├── verdict/                       # PHASE 4
│   │   ├── __init__.py
│   │   ├── hard_fail_logic.py         # Hierarchical verdict
│   │   ├── rationale_builder.py       # Evidence-backed rationale
│   │   └── audit_trail.py             # Full decision logging
│   │
│   ├── pathway_integration/           # Required framework usage
│   │   ├── __init__.py
│   │   ├── document_store.py
│   │   └── retriever.py               # For SUPPORTING evidence, not primary logic
│   │
│   ├── determinism/                   # FIX 6
│   │   ├── __init__.py
│   │   ├── cache_manager.py           # All caching logic
│   │   ├── seed_manager.py            # Reproducibility seeds
│   │   └── llm_wrapper.py             # Deterministic LLM calls
│   │
│   └── safeguards/                    # FIX 7
│       ├── __init__.py
│       ├── rate_limiter.py
│       ├── budget_tracker.py
│       └── query_deduplicator.py
│
├── data/
│   ├── novels/
│   ├── backstories/
│   ├── constraint_graphs/             # Cached preprocessing
│   ├── llm_cache/                     # Cached LLM responses
│   └── outputs/
│
├── tests/
│   ├── test_determinism.py            # Verify same input → same output
│   ├── test_hard_fail.py              # Verify one violation = fail
│   ├── test_temporal.py               # Verify temporal logic
│   └── test_causal.py                 # Verify causal testing
│
├── audit_logs/                        # Decision trails
├── results.csv
├── requirements.txt
└── README.md
```

---

## 🎯 KEY MINDSET SHIFTS

| OLD (v1.0) | NEW (v2.0) |
|------------|------------|
| Retrieve similar text | Build constraint graph |
| Summarize timeline | Enforce temporal logic |
| Pattern match causation | Test necessity/sufficiency/exclusivity |
| Allow character drift | Require transition evidence |
| Average confidence scores | Hard-fail on one contradiction |
| Trust LLM reasoning | Cache + audit + verify |
| Assume good faith usage | Rate limit + budget + dedupe |

---

## 🔑 THE DETECTIVE'S CREED

> "I don't believe the backstory. I **prove** it wrong or **fail to find** contradictions."
> 
> "One broken alibi = guilty. Ten witnesses mean nothing if one is a liar."
> 
> "The novel is the crime scene. The backstory is the suspect's statement. My job is to find the holes."

---

*This is detective work, not creative writing assistance.* 🕵️
