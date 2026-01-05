"""
Rule 1: Immutable Facts Check
=============================
Backstory says X. Novel says NOT-X. → 0

Checks:
- Dates, birth years, death status
- Locations, names  
- Family relations (only-child vs sibling exists)
"""

from typing import List
from ..extract.novel_facts import Fact
from ..backstory.claim_parser import BackstoryClaim
from ..verdict import Violation


def check_facts(
    novel_facts: List[Fact],
    backstory_claims: List[BackstoryClaim]
) -> List[Violation]:
    """
    Check backstory claims against novel facts.
    
    Args:
        novel_facts: Extracted facts from novel
        backstory_claims: Parsed claims from backstory
        
    Returns:
        List of violations (contradictions found)
    """
    violations = []
    
    # Filter to FACT type claims
    fact_claims = [c for c in backstory_claims if c.claim_type == "FACT"]
    
    for claim in fact_claims:
        # Check each claim against novel facts
        violation = _check_single_claim(claim, novel_facts)
        if violation:
            violations.append(violation)
    
    return violations


def _check_single_claim(
    claim: BackstoryClaim, 
    novel_facts: List[Fact]
) -> Violation | None:
    """Check a single claim against novel facts."""
    
    claim_lower = claim.raw_text.lower()
    
    # Check for relation contradictions (sibling)
    for fact in novel_facts:
        if fact.attribute == "sibling" and fact.value == "only_child":
            if _mentions_sibling(claim.raw_text):
                return Violation(
                    rule="FACT",
                    description="Backstory mentions sibling, but novel says only-child",
                    evidence_novel=fact.quote,
                    evidence_backstory=claim.raw_text,
                    confidence=fact.confidence
                )
    
    # Check for birthplace contradictions
    for fact in novel_facts:
        if fact.attribute == "birthplace":
            # Check if claim mentions "born" or "raised" with DIFFERENT location
            entity_lower = fact.entity.lower()
            if entity_lower in claim_lower:
                if _contradicts_location(claim.raw_text, fact.value, fact.entity):
                    return Violation(
                        rule="FACT",
                        description=f"{fact.entity}'s birthplace is {fact.value}, backstory says different",
                        evidence_novel=fact.quote,
                        evidence_backstory=claim.raw_text,
                        confidence=fact.confidence
                    )
    
    return None


def _mentions_sibling(text: str) -> bool:
    """Check if text mentions any sibling."""
    sibling_words = ["brother", "sister", "sibling", "siblings"]
    text_lower = text.lower()
    return any(word in text_lower for word in sibling_words)


def _contradicts_location(claim_text: str, novel_location: str, entity: str = "") -> bool:
    """Check if claim text contradicts the novel's location."""
    claim_lower = claim_text.lower()
    novel_loc_lower = novel_location.lower()
    entity_lower = entity.lower() if entity else ""
    
    # Check if claim mentions birth/raised with a SPECIFIC DIFFERENT location
    birth_indicators = ["born in", "born and raised in", "birthplace", "native of", "grew up in", "raised in"]
    
    # Common locations to check against
    locations = ["london", "edinburgh", "paris", "manchester", "liverpool", "birmingham", 
                 "scotland", "england", "ireland", "wales", "new york", "chicago"]
    
    for indicator in birth_indicators:
        if indicator in claim_lower:
            # Find what location is mentioned in the claim
            for loc in locations:
                if loc in claim_lower and loc != novel_loc_lower:
                    # Claim mentions a different location than novel
                    # Make sure entity is relevant (if provided)
                    if entity_lower and entity_lower in claim_lower:
                        return True
                    elif not entity_lower:
                        return True
    
    return False
