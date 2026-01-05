"""
Novel Causal Extractor (Rule 3)
===============================
Extract explicit causal claims:
- "Y happened because of Z"
- "Y was due to Z"
- "Y as a result of Z"
"""

from dataclasses import dataclass
from typing import List
import re


@dataclass
class CausalClaim:
    """An explicit causal relationship from the novel."""
    effect: str          # What happened (Y)
    cause: str           # Why it happened (Z)
    entity: str          # Character involved
    quote: str           # Supporting quote
    confidence: str      # "STRONG" | "WEAK"


# Causal trigger patterns
CAUSAL_PATTERNS = [
    r"(.+?)\s+because\s+(?:of\s+)?(.+)",
    r"(.+?)\s+due\s+to\s+(.+)",
    r"(.+?)\s+as\s+a\s+result\s+of\s+(.+)",
    r"(.+?)\s+caused\s+by\s+(.+)",
    r"(.+?)\s+resulted\s+from\s+(.+)",
]


def extract_causal(novel_text: str, use_llm: bool = True) -> List[CausalClaim]:
    """
    Extract causal claims from novel.
    
    Args:
        novel_text: Full novel text
        use_llm: If True, use LLM extraction. If False, use regex fallback.
        
    Returns:
        List of causal claims
    """
    if not novel_text.strip():
        return []
    
    if use_llm:
        try:
            from ..llm import extract_causal_llm
            raw_causal = extract_causal_llm(novel_text)
            return [
                CausalClaim(
                    effect=c.get("effect", ""),
                    cause=c.get("cause", ""),
                    entity=c.get("entity", ""),
                    quote=c.get("quote", ""),
                    confidence=c.get("confidence", "STRONG")
                )
                for c in raw_causal
            ]
        except Exception as e:
            print(f"LLM extraction failed: {e}, falling back to regex")
    
    # Fallback: regex-based extraction
    return _extract_causal_regex(novel_text)


def _extract_causal_regex(novel_text: str) -> List[CausalClaim]:
    """Regex-based causal extraction fallback."""
    claims = []
    
    # Split into sentences
    sentences = re.split(r'[.!?]+', novel_text)
    
    for sentence in sentences:
        sentence = sentence.strip()
        if not sentence:
            continue
            
        for pattern in CAUSAL_PATTERNS:
            match = re.search(pattern, sentence, re.IGNORECASE)
            if match:
                claims.append(CausalClaim(
                    effect=match.group(1).strip(),
                    cause=match.group(2).strip(),
                    entity="",
                    quote=sentence,
                    confidence="STRONG"
                ))
                break  # One match per sentence
    
    return claims


# ============================================================
# MANUAL TEST DATA (Day 4)
# ============================================================

SAMPLE_CAUSAL = [
    CausalClaim(
        effect="John left the village",
        cause="his father's betrayal",
        entity="John",
        quote="John left the village because of his father's betrayal.",
        confidence="STRONG"
    ),
    CausalClaim(
        effect="Mary became a doctor",
        cause="her mother's illness",
        entity="Mary",
        quote="Mary became a doctor due to her mother's illness.",
        confidence="STRONG"
    ),
]


def get_sample_causal() -> List[CausalClaim]:
    """Return sample causal claims for testing."""
    return SAMPLE_CAUSAL.copy()
