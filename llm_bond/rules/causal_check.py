"""
Rule 3: Causal Exclusivity Check
================================
Novel says "Y because Z". Backstory says "Y because X". → 0

Only matches EXPLICIT causal language:
- because, due to, as a result of

NOTE: If novel provides multiple explicit causes,
      backstory must not contradict ANY of them.
"""

from typing import List
from ..extract.novel_causal import CausalClaim
from ..backstory.claim_parser import BackstoryClaim
from ..verdict import Violation


def check_causal(
    novel_causal: List[CausalClaim],
    backstory_claims: List[BackstoryClaim]
) -> List[Violation]:
    """
    Check backstory causal claims against novel's explicit causes.
    
    Args:
        novel_causal: Causal claims from novel
        backstory_claims: Parsed claims from backstory
        
    Returns:
        List of violations (conflicting causes)
    """
    violations = []
    
    # Filter to CAUSAL type claims from backstory
    causal_claims = [c for c in backstory_claims if c.claim_type == "CAUSAL"]
    
    for claim in causal_claims:
        violation = _check_causal_claim(claim, novel_causal)
        if violation:
            violations.append(violation)
    
    return violations


def _check_causal_claim(
    claim: BackstoryClaim,
    novel_causes: List[CausalClaim]
) -> Violation | None:
    """Check a single causal claim against novel's causes."""
    
    # Get the effect from backstory claim
    backstory_effect = claim.effect
    backstory_cause = claim.cause
    
    if not backstory_effect or not backstory_cause:
        return None
    
    # Check each novel causal claim
    for novel_claim in novel_causes:
        # Check if effects match (same event/outcome)
        if _effects_match(backstory_effect, novel_claim.effect):
            # Effects match - now check if causes CONFLICT
            if _causes_conflict(backstory_cause, novel_claim.cause):
                return Violation(
                    rule="CAUSAL",
                    description=f"Different cause for same effect",
                    evidence_novel=f"'{novel_claim.effect}' because '{novel_claim.cause}'",
                    evidence_backstory=f"'{backstory_effect}' because '{backstory_cause}'",
                    confidence=novel_claim.confidence
                )
    
    return None


def _effects_match(effect1: str, effect2: str) -> bool:
    """
    Check if two effects describe the same event.
    
    Uses simple word overlap for now.
    TODO: Day 5 - Use LLM for semantic matching
    """
    # Normalize
    e1_words = set(effect1.lower().split())
    e2_words = set(effect2.lower().split())
    
    # Remove common words
    stopwords = {"the", "a", "an", "was", "were", "is", "are", "to", "of", "in", "on"}
    e1_words -= stopwords
    e2_words -= stopwords
    
    # Check overlap
    overlap = len(e1_words & e2_words)
    min_words = min(len(e1_words), len(e2_words))
    
    if min_words == 0:
        return False
    
    # >50% overlap = same effect
    return overlap / min_words > 0.5


def _causes_conflict(cause1: str, cause2: str) -> bool:
    """
    Check if two causes are mutually exclusive.
    
    Two causes conflict if they are DIFFERENT and
    describe incompatible reasons.
    
    Uses simple approach: if they share <20% words, they conflict.
    """
    # Normalize
    c1_words = set(cause1.lower().split())
    c2_words = set(cause2.lower().split())
    
    # Remove common words
    stopwords = {"the", "a", "an", "was", "were", "is", "are", "to", "of", "in", "on", "his", "her"}
    c1_words -= stopwords
    c2_words -= stopwords
    
    if not c1_words or not c2_words:
        return False
    
    # Check overlap
    overlap = len(c1_words & c2_words)
    max_words = max(len(c1_words), len(c2_words))
    
    # <20% overlap = different causes = conflict
    return overlap / max_words < 0.2
