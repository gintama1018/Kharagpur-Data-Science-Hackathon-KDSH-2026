"""
Rule 2: Temporal Impossibility Check
=====================================
Backstory violates temporal constraint → 0

Checks:
- BEFORE: X must precede Y
- AFTER: X must follow Y
- IRREVERSIBLE: Once X happens, cannot undo (death, betrayal)
"""

from typing import List
import re
from ..extract.novel_temporal import TemporalAnchor
from ..backstory.claim_parser import BackstoryClaim
from ..verdict import Violation


def check_temporal(
    novel_temporal: List[TemporalAnchor],
    backstory_claims: List[BackstoryClaim]
) -> List[Violation]:
    """
    Check backstory claims against temporal constraints.
    
    Args:
        novel_temporal: Temporal anchors from novel
        backstory_claims: Parsed claims from backstory
        
    Returns:
        List of violations (temporal impossibilities)
    """
    violations = []
    
    # Filter claims with timestamps
    temporal_claims = [c for c in backstory_claims if c.timestamp]
    
    for claim in temporal_claims:
        violation = _check_temporal_claim(claim, novel_temporal)
        if violation:
            violations.append(violation)
    
    # Also check for sequence violations (marriage before meeting, etc.)
    for claim in backstory_claims:
        seq_violation = _check_sequence_violation(claim, novel_temporal)
        if seq_violation:
            violations.append(seq_violation)
    
    return violations


def _check_temporal_claim(
    claim: BackstoryClaim,
    anchors: List[TemporalAnchor]
) -> Violation | None:
    """Check a single temporal claim against anchors."""
    
    claim_year = _extract_year(claim.timestamp)
    if not claim_year:
        return None
    
    # Check against IRREVERSIBLE events (death is permanent)
    for anchor in anchors:
        if anchor.constraint_type == "IRREVERSIBLE" and anchor.event == "death":
            death_year = _extract_year(anchor.timestamp)
            if death_year and claim_year > death_year:
                # Backstory shows event AFTER death
                entity = anchor.entity
                if entity.lower() in claim.raw_text.lower():
                    return Violation(
                        rule="TEMPORAL",
                        description=f"{entity} died in {death_year}, but backstory shows event in {claim_year}",
                        evidence_novel=anchor.quote,
                        evidence_backstory=claim.raw_text,
                        confidence=anchor.confidence
                    )
        
        # Check birth constraint (nothing before birth)
        if anchor.constraint_type == "IRREVERSIBLE" and anchor.event == "birth":
            birth_year = _extract_year(anchor.timestamp)
            if birth_year and claim_year < birth_year:
                entity = anchor.entity
                if entity.lower() in claim.raw_text.lower():
                    return Violation(
                        rule="TEMPORAL",
                        description=f"{entity} born in {birth_year}, but backstory shows event in {claim_year}",
                        evidence_novel=anchor.quote,
                        evidence_backstory=claim.raw_text,
                        confidence=anchor.confidence
                    )
    
    return None


def _extract_year(timestamp: str | None) -> int | None:
    """Extract year from timestamp string."""
    if not timestamp:
        return None
    match = re.search(r'\b(1[89]\d{2}|20[0-2]\d)\b', str(timestamp))
    return int(match.group(1)) if match else None


def _check_sequence_violation(
    claim: BackstoryClaim,
    anchors: List[TemporalAnchor]
) -> Violation | None:
    """
    Check for sequence violations like marriage before meeting.
    """
    claim_lower = claim.raw_text.lower()
    
    # Extract year from claim
    claim_year = _extract_year(claim.raw_text)
    if not claim_year:
        return None
    
    # Check for marriage claims
    if any(word in claim_lower for word in ["married", "wedding", "marriage"]):
        # Find meeting/first_meeting anchor
        for anchor in anchors:
            if anchor.event in ["first_meeting", "meeting"]:
                meeting_year = _extract_year(anchor.timestamp)
                if meeting_year and claim_year < meeting_year:
                    return Violation(
                        rule="TEMPORAL",
                        description=f"Marriage in {claim_year} but they met in {meeting_year} - cannot marry before meeting",
                        evidence_novel=anchor.quote,
                        evidence_backstory=claim.raw_text,
                        confidence="STRONG"
                    )
            
            # Also check against explicit marriage dates in novel
            if anchor.event == "marriage":
                novel_marriage_year = _extract_year(anchor.timestamp)
                if novel_marriage_year and claim_year != novel_marriage_year:
                    return Violation(
                        rule="TEMPORAL",
                        description=f"Novel says marriage in {novel_marriage_year}, backstory says {claim_year}",
                        evidence_novel=anchor.quote,
                        evidence_backstory=claim.raw_text,
                        confidence="STRONG"
                    )
    
    return None


# ============================================================
# ADDITIONAL TEMPORAL PATTERNS (for regex-based detection)
# ============================================================

SEQUENCE_PATTERNS = [
    (r"before\s+(\w+)\s+(died|death|passed)", "BEFORE_DEATH"),
    (r"after\s+(\w+)\s+(died|death|passed)", "AFTER_DEATH"),
    (r"before\s+(\w+)\s+was\s+born", "BEFORE_BIRTH"),
    (r"after\s+(\w+)\s+was\s+born", "AFTER_BIRTH"),
]


def detect_sequence_violations(backstory_text: str, novel_temporal: List[TemporalAnchor]) -> List[Violation]:
    """
    Detect sequence-based temporal violations using patterns.
    
    Example: "before John died" when John is still alive in novel's timeline
    """
    violations = []
    
    # TODO: Implement sequence pattern matching
    
    return violations
