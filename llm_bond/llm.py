"""
LLM Extraction Engine
=====================
Deterministic LLM calls with caching.
Temperature=0, seed=42 for reproducibility.
"""

import json
import os
from typing import List, Dict, Any, Optional
from pathlib import Path

from dotenv import load_dotenv
from litellm import completion

from .cache import get_cached, set_cache
from .config import LLM_CONFIG

# Load environment variables
load_dotenv()


def call_llm(
    prompt: str,
    system_prompt: str = "You are a precise information extractor.",
    use_cache: bool = True
) -> str:
    """
    Make a deterministic LLM call with caching.
    
    Args:
        prompt: User prompt
        system_prompt: System instruction
        use_cache: Whether to use cached responses
        
    Returns:
        LLM response text
    """
    # Create cache key from full context
    cache_key = f"{system_prompt}|||{prompt}"
    
    # Check cache first
    if use_cache:
        cached = get_cached(cache_key)
        if cached:
            return cached
    
    # Make LLM call
    response = completion(
        model=LLM_CONFIG.get("model", "gpt-4o-mini"),
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": prompt}
        ],
        temperature=LLM_CONFIG["temperature"],
        seed=LLM_CONFIG["seed"],
        top_p=LLM_CONFIG.get("top_p", 1.0),
    )
    
    result = response.choices[0].message.content
    
    # Cache the response
    if use_cache:
        set_cache(cache_key, result)
    
    return result


def extract_json(response: str) -> Dict[str, Any]:
    """Extract JSON from LLM response, handling markdown blocks."""
    # Try to find JSON in markdown code blocks
    if "```json" in response:
        start = response.find("```json") + 7
        end = response.find("```", start)
        response = response[start:end].strip()
    elif "```" in response:
        start = response.find("```") + 3
        end = response.find("```", start)
        response = response[start:end].strip()
    
    try:
        return json.loads(response)
    except json.JSONDecodeError:
        return {"error": "Failed to parse JSON", "raw": response}


# ============================================================
# EXTRACTION PROMPTS
# ============================================================

FACTS_SYSTEM = """You are a precise fact extractor. Extract ONLY explicitly stated facts.
Output valid JSON only. No explanations."""

FACTS_PROMPT = """Extract all immutable facts from this novel text about characters.

Focus on:
- Birth years, death years, ages
- Locations (birthplace, residence)
- Family relations (siblings, parents, children)
- Physical traits explicitly stated
- Occupations explicitly stated

For each fact, include:
- entity: Character name
- attribute: Type of fact (birth_year, death_year, birthplace, sibling, occupation, etc.)
- value: The actual value
- quote: Exact quote from text supporting this fact
- confidence: "STRONG" if explicitly stated, "WEAK" if inferred

Output format:
```json
{
  "facts": [
    {"entity": "John", "attribute": "birth_year", "value": 1920, "quote": "John was born in 1920", "confidence": "STRONG"},
    ...
  ]
}
```

Novel text:
---
{novel_text}
---

Extract facts (JSON only):"""


TEMPORAL_SYSTEM = """You are a temporal sequence analyzer. Extract time-based constraints.
Output valid JSON only. No explanations."""

TEMPORAL_PROMPT = """Extract all temporal constraints from this novel text.

Focus on:
- Death dates (IRREVERSIBLE - person cannot act after death)
- Birth dates (IRREVERSIBLE - person cannot act before birth)  
- Event sequences (X happened BEFORE Y, X happened AFTER Y)
- Marriage dates, graduation dates, key life events

For each constraint, include:
- entity: Character name
- event: What happened (birth, death, marriage, etc.)
- timestamp: Date/year if explicitly stated, null if not
- constraint_type: "IRREVERSIBLE" | "BEFORE" | "AFTER"
- related_event: For BEFORE/AFTER, what other event this relates to
- quote: Exact supporting quote
- confidence: "STRONG" | "WEAK"

Output format:
```json
{
  "temporal": [
    {"entity": "John", "event": "death", "timestamp": "1985", "constraint_type": "IRREVERSIBLE", "related_event": null, "quote": "John died in 1985", "confidence": "STRONG"},
    ...
  ]
}
```

Novel text:
---
{novel_text}
---

Extract temporal constraints (JSON only):"""


CAUSAL_SYSTEM = """You are a causal relationship extractor. Find explicit cause-effect statements.
Output valid JSON only. No explanations."""

CAUSAL_PROMPT = """Extract all EXPLICIT causal relationships from this novel text.

ONLY extract statements with explicit causal language:
- "because", "because of"
- "due to"
- "as a result of"
- "caused by"
- "resulted from"
- "led to"

For each causal relationship:
- effect: What happened (the result)
- cause: Why it happened (the reason)
- entity: Main character involved
- quote: Exact quote containing the causal statement
- confidence: "STRONG" if explicit causal language used

Do NOT extract:
- Implied causation
- Speculation about reasons
- Character motivations without explicit causal language

Output format:
```json
{
  "causal": [
    {"effect": "John left the village", "cause": "his father's betrayal", "entity": "John", "quote": "John left the village because of his father's betrayal", "confidence": "STRONG"},
    ...
  ]
}
```

Novel text:
---
{novel_text}
---

Extract causal relationships (JSON only):"""


def extract_facts_llm(novel_text: str) -> List[Dict[str, Any]]:
    """Extract facts using LLM."""
    from .safety import normalize_facts, deduplicate_facts
    
    prompt = FACTS_PROMPT.format(novel_text=novel_text[:15000])  # Limit context
    response = call_llm(prompt, FACTS_SYSTEM)
    data = extract_json(response)
    facts = data.get("facts", [])
    
    # FIX 1: Normalize extraction drift
    facts = [normalize_facts(f) for f in facts]
    
    # FIX 4: Deduplicate
    facts = deduplicate_facts(facts)
    
    return facts


def extract_temporal_llm(novel_text: str) -> List[Dict[str, Any]]:
    """Extract temporal constraints using LLM."""
    from .safety import normalize_facts, deduplicate_facts
    
    prompt = TEMPORAL_PROMPT.format(novel_text=novel_text[:15000])
    response = call_llm(prompt, TEMPORAL_SYSTEM)
    data = extract_json(response)
    temporal = data.get("temporal", [])
    
    # FIX 1: Normalize
    temporal = [normalize_facts(t) for t in temporal]
    
    return temporal


def extract_causal_llm(novel_text: str) -> List[Dict[str, Any]]:
    """Extract causal relationships using LLM."""
    prompt = CAUSAL_PROMPT.format(novel_text=novel_text[:15000])
    response = call_llm(prompt, CAUSAL_SYSTEM)
    data = extract_json(response)
    return data.get("causal", [])
