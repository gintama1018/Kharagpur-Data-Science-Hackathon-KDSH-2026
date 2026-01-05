"""
Verdict Engine
===============
Final decision logic: ONE violation = CONTRADICT (0)
"""

from dataclasses import dataclass, field
from typing import List


@dataclass
class Violation:
    """A detected contradiction."""
    rule: str           # "FACT" | "TEMPORAL" | "CAUSAL"
    description: str    # Human-readable explanation
    evidence_novel: str # Quote/fact from novel
    evidence_backstory: str  # Contradicting claim from backstory
    confidence: str     # "STRONG" | "WEAK"
    
    def __hash__(self):
        """Make hashable for deduplication. Same rule+description = same violation."""
        return hash((self.rule, self.description))
    
    def __eq__(self, other):
        """Equality check for dedup. Multiple backstory sentences = one violation."""
        if not isinstance(other, Violation):
            return False
        return (self.rule == other.rule and 
                self.description == other.description)


def decide(violations: List[Violation]) -> int:
    """
    Final verdict.
    
    Args:
        violations: List of detected violations
        
    Returns:
        0 = CONTRADICT (at least one STRONG violation)
        1 = CONSISTENT (no STRONG violations)
    """
    # Only STRONG violations count
    strong_violations = [v for v in violations if v.confidence == "STRONG"]
    
    if strong_violations:
        return 0  # CONTRADICT
    return 1  # CONSISTENT


def format_report(violations: List[Violation]) -> str:
    """Generate human-readable report of violations."""
    if not violations:
        return "✅ No contradictions found. Backstory is CONSISTENT."
    
    lines = ["❌ CONTRADICTIONS DETECTED:\n"]
    for i, v in enumerate(violations, 1):
        lines.append(f"  [{i}] {v.rule} ({v.confidence})")
        lines.append(f"      Novel: {v.evidence_novel}")
        lines.append(f"      Backstory: {v.evidence_backstory}")
        lines.append(f"      → {v.description}\n")
    
    strong_count = sum(1 for v in violations if v.confidence == "STRONG")
    lines.append(f"VERDICT: {strong_count} STRONG violation(s) → 0 (CONTRADICT)")
    
    return "\n".join(lines)
