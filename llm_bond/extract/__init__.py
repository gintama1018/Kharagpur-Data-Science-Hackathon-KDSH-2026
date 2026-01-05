"""Novel extraction modules."""
from .novel_facts import extract_facts
from .novel_temporal import extract_temporal
from .novel_causal import extract_causal

__all__ = ["extract_facts", "extract_temporal", "extract_causal"]
