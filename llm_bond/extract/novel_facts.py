"""
Novel Facts Extractor (Rule 1)
==============================
Extract immutable facts from novel:
- Dates, birth years, death status
- Locations, names
- Family relations
"""

from dataclasses import dataclass
from typing import List, Dict, Any


@dataclass
class Fact:
    """An immutable fact from the novel."""
    entity: str          # Character or entity name
    attribute: str       # birth_year, death_year, location, relation, etc.
    value: Any           # The actual value
    quote: str           # Supporting quote from novel
    confidence: str      # "STRONG" (explicit) | "WEAK" (inferred)


def extract_facts(novel_text: str, use_llm: bool = True) -> List[Fact]:
    """
    Extract immutable facts from novel text.
    
    Args:
        novel_text: Full novel text
        use_llm: If True, use LLM extraction. If False, use regex fallback.
        
    Returns:
        List of extracted facts
    """
    if not novel_text.strip():
        return []
    
    if use_llm:
        try:
            from ..llm import extract_facts_llm
            from ..safety import mark_confidence
            raw_facts = extract_facts_llm(novel_text)
            facts = []
            for f in raw_facts:
                quote = f.get("quote", "")
                # FIX 2: Check for quote truncation
                confidence = mark_confidence(quote, f.get("confidence", "STRONG"))
                facts.append(Fact(
                    entity=f.get("entity", ""),
                    attribute=f.get("attribute", ""),
                    value=f.get("value", ""),
                    quote=quote,
                    confidence=confidence
                ))
            return facts
        except Exception as e:
            print(f"LLM extraction failed: {e}, falling back to regex")
    
    # Fallback: regex-based extraction
    return _extract_facts_regex(novel_text)


def _extract_facts_regex(novel_text: str) -> List[Fact]:
    """Regex-based fact extraction fallback."""
    import re
    facts = []
    
    # Birth year pattern
    birth_pattern = r"(\w+)\s+was\s+born\s+(?:in\s+)?(?:the\s+)?(?:\w+\s+of\s+)?(\d{4})"
    for match in re.finditer(birth_pattern, novel_text, re.IGNORECASE):
        facts.append(Fact(
            entity=match.group(1),
            attribute="birth_year",
            value=int(match.group(2)),
            quote=match.group(0),
            confidence="STRONG"
        ))
    
    # Death year pattern
    death_pattern = r"(\w+)\s+(?:passed away|died)\s+(?:peacefully\s+)?(?:in\s+)?(\d{4})"
    for match in re.finditer(death_pattern, novel_text, re.IGNORECASE):
        facts.append(Fact(
            entity=match.group(1),
            attribute="death_year",
            value=int(match.group(2)),
            quote=match.group(0),
            confidence="STRONG"
        ))
    
    # Only child pattern
    only_child_pattern = r"(\w+)\s+was\s+an\s+only\s+child"
    for match in re.finditer(only_child_pattern, novel_text, re.IGNORECASE):
        facts.append(Fact(
            entity=match.group(1),
            attribute="sibling",
            value="only_child",
            quote=match.group(0),
            confidence="STRONG"
        ))
    
    # Birthplace pattern
    birthplace_pattern = r"[Bb]orn\s+and\s+raised\s+in\s+(\w+),\s+(\w+)"
    for match in re.finditer(birthplace_pattern, novel_text):
        facts.append(Fact(
            entity=match.group(2),
            attribute="birthplace",
            value=match.group(1),
            quote=match.group(0),
            confidence="STRONG"
        ))
    
    return facts


def facts_to_dict(facts: List[Fact]) -> Dict[str, Dict[str, Any]]:
    """
    Convert facts to lookup dictionary.
    
    Structure: {entity: {attribute: value}}
    """
    result: Dict[str, Dict[str, Any]] = {}
    for fact in facts:
        if fact.entity not in result:
            result[fact.entity] = {}
        result[fact.entity][fact.attribute] = {
            "value": fact.value,
            "quote": fact.quote,
            "confidence": fact.confidence
        }
    return result


# ============================================================
# MANUAL TEST DATA (Day 1-2)
# Delete after LLM integration works
# ============================================================

SAMPLE_FACTS = [
    Fact(
        entity="John",
        attribute="birth_year",
        value=1920,
        quote="John was born in the winter of 1920.",
        confidence="STRONG"
    ),
    Fact(
        entity="John",
        attribute="death_year",
        value=1985,
        quote="John passed away peacefully in 1985.",
        confidence="STRONG"
    ),
    Fact(
        entity="Mary",
        attribute="sibling",
        value="only_child",
        quote="Mary, an only child, never knew sibling rivalry.",
        confidence="STRONG"
    ),
    Fact(
        entity="Mary",
        attribute="birthplace",
        value="London",
        quote="Born and raised in London, Mary knew every street.",
        confidence="STRONG"
    ),
]


def get_sample_facts() -> List[Fact]:
    """Return sample facts for testing."""
    return SAMPLE_FACTS.copy()
