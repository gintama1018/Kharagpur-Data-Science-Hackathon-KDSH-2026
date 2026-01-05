"""
Backstory Claim Parser
======================
Parse backstory into structured claims for comparison.
"""

from dataclasses import dataclass
from typing import List, Optional
import re
import json


@dataclass
class BackstoryClaim:
    """A claim extracted from the backstory."""
    claim_type: str      # "FACT" | "TEMPORAL" | "CAUSAL"
    entity: str          # Character involved
    attribute: Optional[str]  # For facts: birth_year, location, etc.
    value: Optional[str]      # The claimed value
    cause: Optional[str]      # For causal claims
    effect: Optional[str]     # For causal claims
    timestamp: Optional[str]  # For temporal claims
    raw_text: str        # Original text


def parse_backstory(backstory_text: str) -> List[BackstoryClaim]:
    """
    Parse backstory into structured claims.
    
    Args:
        backstory_text: Raw backstory text or JSON
        
    Returns:
        List of claims to check against novel
    """
    claims = []
    
    # Try parsing as JSON first
    try:
        data = json.loads(backstory_text)
        if isinstance(data, dict):
            backstory_text = data.get("backstory", data.get("text", str(data)))
    except json.JSONDecodeError:
        pass  # Not JSON, use as-is
    
    # Split into sentences
    sentences = re.split(r'[.!?]+', backstory_text)
    
    for sentence in sentences:
        sentence = sentence.strip()
        if not sentence:
            continue
        
        # Check for date/year mentions (potential temporal/fact claims)
        year_match = re.search(r'\b(1[89]\d{2}|20[0-2]\d)\b', sentence)
        
        # Check for causal language
        is_causal = any(word in sentence.lower() for word in 
                       ["because", "due to", "as a result", "caused by"])
        
        # Check for family relations
        is_relation = any(word in sentence.lower() for word in
                         ["brother", "sister", "father", "mother", "son", 
                          "daughter", "only child", "sibling"])
        
        # Classify claim
        if is_causal:
            # Extract cause-effect
            causal_match = re.search(
                r"(.+?)\s+(?:because|due to|as a result of)\s+(.+)",
                sentence, re.IGNORECASE
            )
            if causal_match:
                claims.append(BackstoryClaim(
                    claim_type="CAUSAL",
                    entity="",  # TODO: Extract entity
                    attribute=None,
                    value=None,
                    cause=causal_match.group(2).strip(),
                    effect=causal_match.group(1).strip(),
                    timestamp=None,
                    raw_text=sentence
                ))
        elif year_match:
            claims.append(BackstoryClaim(
                claim_type="TEMPORAL",
                entity="",  # TODO: Extract entity
                attribute=None,
                value=None,
                cause=None,
                effect=None,
                timestamp=year_match.group(1),
                raw_text=sentence
            ))
        elif is_relation:
            claims.append(BackstoryClaim(
                claim_type="FACT",
                entity="",
                attribute="relation",
                value=sentence,  # Full sentence as value for now
                cause=None,
                effect=None,
                timestamp=None,
                raw_text=sentence
            ))
        else:
            # Generic fact claim
            claims.append(BackstoryClaim(
                claim_type="FACT",
                entity="",
                attribute="general",
                value=sentence,
                cause=None,
                effect=None,
                timestamp=None,
                raw_text=sentence
            ))
    
    return claims


# ============================================================
# SAMPLE BACKSTORIES FOR TESTING
# ============================================================

SAMPLE_BACKSTORIES = {
    "consistent_1": """
    John was a quiet man who lived in the village until 1950.
    He met Mary at a local fair.
    """,
    
    "contradict_fact": """
    Mary had a brother named Tom who helped her through school.
    """,  # Novel says Mary is an only child
    
    "contradict_temporal": """
    John visited Paris in 1990 for his retirement celebration.
    """,  # Novel says John died in 1985
    
    "contradict_causal": """
    John left the village because of the great flood.
    """,  # Novel says he left because of his father's betrayal
}


def get_sample_backstory(key: str) -> str:
    """Get sample backstory for testing."""
    return SAMPLE_BACKSTORIES.get(key, "")
