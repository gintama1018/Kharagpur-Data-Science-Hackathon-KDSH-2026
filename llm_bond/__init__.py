"""
LLM BOND: THE DETECTIVE
=======================
Backstory contradiction detection system.

The 3 Rules:
1. IMMUTABLE FACTS - Backstory says X, Novel says NOT-X → 0
2. TEMPORAL IMPOSSIBILITY - Violates time constraints → 0
3. CAUSAL EXCLUSIVITY - Different explicit cause for same effect → 0

IF NONE FIRE → 1 (CONSISTENT)
IF ANY FIRE → 0 (CONTRADICT)
"""

from .main import run_detection
from .verdict import Violation, decide

__version__ = "0.1.0"
__all__ = ["run_detection", "Violation", "decide"]
