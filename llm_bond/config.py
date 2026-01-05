"""
LLM BOND - Configuration
========================
3 RULES. NOTHING ELSE.
"""

# =============================================================================
# LLM SETTINGS (Deterministic)
# =============================================================================
LLM_CONFIG = {
    "model": "gpt-4o-mini",  # Fast, cheap, good enough
    "temperature": 0.0,
    "top_p": 1.0,
    "seed": 42,
    "max_tokens": 4096,
}

# Alternative models (via LiteLLM):
# "model": "gpt-4o"           # Better but slower/expensive
# "model": "claude-3-haiku"   # Fast Anthropic option
# "model": "gemini/gemini-pro" # Google option

# =============================================================================
# PATHS
# =============================================================================
CACHE_DIR = "cache/"
NOVELS_DIR = "data/novels/"
BACKSTORIES_DIR = "data/backstories/"
OUTPUT_FILE = "results.csv"

# =============================================================================
# THE 3 RULES (ONLY THESE DECIDE)
# =============================================================================
RULES_ENABLED = {
    "factual": True,      # Rule 1: Immutable facts
    "temporal": True,     # Rule 2: Before/After/Irreversible
    "causal": True,       # Rule 3: Explicit causal conflict (Q3 only)
}

# =============================================================================
# WHAT IS *NOT* IN THE DECISION PATH
# =============================================================================
FUTURE_WORK = """
These are documented but NOT implemented:
- Character State Machine
- Expectation Violation Test
- Cross-Character Logic
- Salience Scoring
- Full Causal Test (Q1, Q2)
- Narrative Authority Hierarchy
- Style Detector
- 3-tier Confidence Levels

Rule: If it can't be tested in 1 day, it's not for the contest.
"""

# =============================================================================
# VERDICT LOGIC
# =============================================================================
# If ANY rule fires → 0 (CONTRADICT)
# If NONE fire → 1 (CONSISTENT)
# That's it.
