"""
Novel Temporal Extractor (Rule 2)
=================================
Extract temporal constraints:
- BEFORE: X must precede Y
- AFTER: X must follow Y  
- IRREVERSIBLE: Once X happens, cannot undo
"""

from dataclasses import dataclass
from typing import List, Optional
import re


@dataclass
class TemporalAnchor:
    """A temporal constraint from the novel."""
    entity: str              # Character involved
    event: str               # What happened
    timestamp: Optional[str] # Date/year if explicit
    constraint_type: str     # "BEFORE" | "AFTER" | "IRREVERSIBLE"
    related_event: Optional[str]  # The other event in sequence
    quote: str               # Supporting quote
    confidence: str          # "STRONG" | "WEAK"


def extract_temporal(novel_text: str, use_llm: bool = True) -> List[TemporalAnchor]:
    """
    Extract temporal anchors from novel.
    
    Args:
        novel_text: Full novel text
        use_llm: If True, use LLM extraction. If False, use regex fallback.
        
    Returns:
        List of temporal anchors
    """
    if not novel_text.strip():
        return []
    
    if use_llm:
        try:
            from ..llm import extract_temporal_llm
            raw_temporal = extract_temporal_llm(novel_text)
            return [
                TemporalAnchor(
                    entity=t.get("entity", ""),
                    event=t.get("event", ""),
                    timestamp=t.get("timestamp"),
                    constraint_type=t.get("constraint_type", "IRREVERSIBLE"),
                    related_event=t.get("related_event"),
                    quote=t.get("quote", ""),
                    confidence=t.get("confidence", "STRONG")
                )
                for t in raw_temporal
            ]
        except Exception as e:
            print(f"LLM extraction failed: {e}, falling back to regex")
    
    # Fallback: regex-based extraction
    return _extract_temporal_regex(novel_text)


def _extract_temporal_regex(novel_text: str) -> List[TemporalAnchor]:
    """Regex-based temporal extraction fallback."""
    anchors = []
    
    # Pattern 1: Death dates (IRREVERSIBLE)
    death_pattern = r"(\w+)\s+(?:died|passed away|was killed)\s+(?:peacefully\s+)?(?:in\s+)?(\d{4})"
    for match in re.finditer(death_pattern, novel_text, re.IGNORECASE):
        anchors.append(TemporalAnchor(
            entity=match.group(1),
            event="death",
            timestamp=match.group(2),
            constraint_type="IRREVERSIBLE",
            related_event=None,
            quote=match.group(0),
            confidence="STRONG"
        ))
    
    # Pattern 2: Birth dates
    birth_pattern = r"(\w+)\s+was\s+born\s+(?:in\s+)?(?:the\s+)?(?:\w+\s+of\s+)?(\d{4})"
    for match in re.finditer(birth_pattern, novel_text, re.IGNORECASE):
        anchors.append(TemporalAnchor(
            entity=match.group(1),
            event="birth",
            timestamp=match.group(2),
            constraint_type="IRREVERSIBLE",
            related_event=None,
            quote=match.group(0),
            confidence="STRONG"
        ))
    
    # Pattern 3: Marriage dates
    marriage_pattern = r"(?:married|wedding)\s+(?:in\s+)?(\d{4})"
    for match in re.finditer(marriage_pattern, novel_text, re.IGNORECASE):
        anchors.append(TemporalAnchor(
            entity="",  # Need context
            event="marriage",
            timestamp=match.group(1),
            constraint_type="IRREVERSIBLE",
            related_event=None,
            quote=match.group(0),
            confidence="STRONG"
        ))
    
    # Pattern 4: Met in year
    met_pattern = r"[Tt]hey\s+met\s+(?:at\s+\w+\s+\w+\s+)?in\s+(\d{4})"
    for match in re.finditer(met_pattern, novel_text):
        anchors.append(TemporalAnchor(
            entity="",
            event="first_meeting",
            timestamp=match.group(1),
            constraint_type="BEFORE",
            related_event="marriage",
            quote=match.group(0),
            confidence="STRONG"
        ))
    
    return anchors


# ============================================================
# MANUAL TEST DATA (Day 3)
# ============================================================

SAMPLE_TEMPORAL = [
    TemporalAnchor(
        entity="John",
        event="death",
        timestamp="1985",
        constraint_type="IRREVERSIBLE",
        related_event=None,
        quote="John passed away in 1985.",
        confidence="STRONG"
    ),
    TemporalAnchor(
        entity="John",
        event="birth",
        timestamp="1920",
        constraint_type="IRREVERSIBLE",
        related_event=None,
        quote="John was born in 1920.",
        confidence="STRONG"
    ),
    TemporalAnchor(
        entity="Mary",
        event="marriage",
        timestamp="1945",
        constraint_type="AFTER",
        related_event="meeting John",
        quote="They married in 1945, three years after they met.",
        confidence="STRONG"
    ),
]


def get_sample_temporal() -> List[TemporalAnchor]:
    """Return sample temporal anchors for testing."""
    return SAMPLE_TEMPORAL.copy()
