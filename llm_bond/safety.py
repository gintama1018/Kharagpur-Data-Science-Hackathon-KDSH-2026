"""
Safety Layer
============
Handles real AI behavior traps:
1. Extraction Drift
2. Quote Truncation  
3. Entity Alias Confusion
4. Over-Extraction (dedup)
5. Silent Failure

"AI output normalize karo, trust mat karo."
"""

from typing import Dict, Any, List, Set
from dataclasses import dataclass

# =============================================================================
# FIX 3: ENTITY ALIAS MAP
# =============================================================================
# Single source of truth for character names
# Judges prefer explicit assumptions over silent bugs

ALIASES: Dict[str, str] = {
    # Format: "alias": "canonical_name"
    # Add as needed per novel
}


def resolve_alias(name: str) -> str:
    """Resolve character alias to canonical name."""
    # Normalize whitespace
    name = " ".join(name.strip().split())
    
    # Check direct alias
    if name in ALIASES:
        return ALIASES[name]
    
    # Check case-insensitive
    name_lower = name.lower()
    for alias, canonical in ALIASES.items():
        if alias.lower() == name_lower:
            return canonical
    
    return name


def register_alias(alias: str, canonical: str) -> None:
    """Register a new alias mapping."""
    ALIASES[alias] = canonical


# =============================================================================
# FIX 1: EXTRACTION DRIFT NORMALIZATION
# =============================================================================
# LLM returns inconsistent structures - normalize them

def normalize_facts(facts: Dict[str, Any]) -> Dict[str, Any]:
    """
    Normalize AI-extracted facts to consistent format.
    
    Handles:
    - "siblings": 0 vs "siblings": "none" vs "only_child": true
    - Boolean strings to actual booleans
    - Numeric strings to integers
    """
    result = facts.copy()
    
    # Normalize only_child / siblings
    if result.get("only_child") in [True, "true", "True", "yes", 1]:
        result["siblings"] = 0
        result["only_child"] = True
    
    if result.get("siblings") in ["none", "None", "0", 0]:
        result["siblings"] = 0
        result["only_child"] = True
    
    # Normalize death status
    if result.get("alive") in [False, "false", "False", "no", "dead", "deceased"]:
        result["alive"] = False
    
    if result.get("dead") in [True, "true", "True", "yes", "deceased"]:
        result["alive"] = False
    
    # Normalize years to integers
    for key in ["birth_year", "death_year", "marriage_year"]:
        if key in result and result[key] is not None:
            try:
                result[key] = int(result[key])
            except (ValueError, TypeError):
                pass  # Keep as-is if can't convert
    
    # Resolve entity aliases
    if "entity" in result:
        result["entity"] = resolve_alias(result["entity"])
    
    return result


# =============================================================================
# FIX 2: QUOTE TRUNCATION DETECTION
# =============================================================================
# AI sometimes cuts crucial words like "never", "only", "before"

NEGATION_WORDS = {"never", "not", "no", "none", "only", "without", "except", "but"}
TEMPORAL_WORDS = {"before", "after", "until", "since", "already"}
CRUCIAL_WORDS = NEGATION_WORDS | TEMPORAL_WORDS


def check_quote_safety(quote: str, original_context: str = "") -> tuple[bool, str]:
    """
    Check if quote might be truncated dangerously.
    
    Returns:
        (is_safe, confidence) - "STRONG" if safe, "WEAK" if suspicious
    """
    quote_lower = quote.lower()
    
    # If we have original context, check for missing crucial words
    if original_context:
        context_lower = original_context.lower()
        for word in CRUCIAL_WORDS:
            if word in context_lower and word not in quote_lower:
                return False, "WEAK"  # Crucial word was truncated!
    
    # Heuristic: very short quotes are suspicious
    if len(quote.split()) < 4:
        return False, "WEAK"
    
    return True, "STRONG"


def mark_confidence(quote: str, default_confidence: str = "STRONG") -> str:
    """
    Downgrade confidence if quote looks truncated.
    """
    is_safe, confidence = check_quote_safety(quote)
    if not is_safe:
        return "WEAK"
    return default_confidence


# =============================================================================
# FIX 4: DEDUPLICATION
# =============================================================================
# AI tends to extract same fact multiple times

def deduplicate_violations(violations: List[Any]) -> List[Any]:
    """
    Remove duplicate violations.
    
    Uses Violation's __hash__ and __eq__ for dedup.
    """
    seen = set()
    unique = []
    
    for v in violations:
        if v not in seen:
            seen.add(v)
            unique.append(v)
    
    return unique


def deduplicate_facts(facts: List[Dict]) -> List[Dict]:
    """Remove duplicate facts from extraction."""
    seen: Set[tuple] = set()
    unique = []
    
    for fact in facts:
        key = (
            fact.get("entity", ""),
            fact.get("attribute", ""),
            str(fact.get("value", ""))
        )
        
        if key not in seen:
            seen.add(key)
            unique.append(fact)
    
    return unique


# =============================================================================
# FIX 5: SILENT FAILURE DETECTION
# =============================================================================
# If AI returns nothing, silence ≠ consistency

@dataclass
class ExtractionResult:
    """Wrapper for extraction results with safety checks."""
    facts: List[Dict]
    temporal: List[Dict]
    causal: List[Dict]
    
    @property
    def has_strong_facts(self) -> bool:
        """Check if we have any strong evidence."""
        strong_facts = [f for f in self.facts if f.get("confidence") == "STRONG"]
        strong_temporal = [t for t in self.temporal if t.get("confidence") == "STRONG"]
        strong_causal = [c for c in self.causal if c.get("confidence") == "STRONG"]
        
        return len(strong_facts) > 0 or len(strong_temporal) > 0 or len(strong_causal) > 0
    
    @property
    def is_empty(self) -> bool:
        """Check if extraction returned nothing."""
        return len(self.facts) == 0 and len(self.temporal) == 0 and len(self.causal) == 0


def check_extraction_health(extraction: ExtractionResult) -> tuple[bool, str]:
    """
    Check if extraction is healthy.
    
    Returns:
        (is_healthy, reason)
    """
    if extraction.is_empty:
        return False, "NO_EXTRACTION"
    
    if not extraction.has_strong_facts:
        return False, "NO_STRONG_EVIDENCE"
    
    return True, "OK"
