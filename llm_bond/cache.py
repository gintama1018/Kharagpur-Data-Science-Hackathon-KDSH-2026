"""
LLM Response Cache
==================
Simple file-based caching for deterministic LLM responses.
Key = hash(prompt), Value = response
"""

import hashlib
import json
from pathlib import Path
from typing import Optional

CACHE_DIR = Path(__file__).parent.parent / "data" / "cache"


def _hash_prompt(prompt: str) -> str:
    """Create unique hash for prompt."""
    return hashlib.sha256(prompt.encode()).hexdigest()[:16]


def get_cached(prompt: str) -> Optional[str]:
    """Get cached response if exists."""
    cache_file = CACHE_DIR / f"{_hash_prompt(prompt)}.json"
    if cache_file.exists():
        with open(cache_file, "r", encoding="utf-8") as f:
            data = json.load(f)
            return data.get("response")
    return None


def set_cache(prompt: str, response: str) -> None:
    """Cache a response."""
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    cache_file = CACHE_DIR / f"{_hash_prompt(prompt)}.json"
    with open(cache_file, "w", encoding="utf-8") as f:
        json.dump({"prompt": prompt, "response": response}, f, indent=2)


def clear_cache() -> int:
    """Clear all cached responses. Returns count deleted."""
    if not CACHE_DIR.exists():
        return 0
    count = 0
    for f in CACHE_DIR.glob("*.json"):
        f.unlink()
        count += 1
    return count
