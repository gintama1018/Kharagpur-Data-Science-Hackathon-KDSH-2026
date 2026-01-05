"""
LLM BOND: THE DETECTIVE
=======================
Main entry point for backstory contradiction detection.

Usage:
    python -m llm_bond.main --novel data/novels/sample.txt --backstory data/backstories/test.json
    python -m llm_bond.main --test  # Run with sample data
"""

import argparse
from pathlib import Path
from typing import List

from .extract.novel_facts import extract_facts, get_sample_facts, Fact
from .extract.novel_temporal import extract_temporal, get_sample_temporal, TemporalAnchor
from .extract.novel_causal import extract_causal, get_sample_causal, CausalClaim
from .backstory.claim_parser import parse_backstory, get_sample_backstory
from .rules.fact_check import check_facts
from .rules.temporal_check import check_temporal
from .rules.causal_check import check_causal
from .verdict import Violation, decide, format_report
from .safety import deduplicate_violations, ExtractionResult, check_extraction_health


def run_detection(
    novel_text: str,
    backstory_text: str,
    use_sample_data: bool = False,
    use_llm: bool = False,
    conservative_on_empty: bool = True
) -> tuple[int, List[Violation]]:
    """
    Run full contradiction detection pipeline.
    
    Args:
        novel_text: Full novel text
        backstory_text: Backstory to check
        use_sample_data: If True, use hardcoded test data
        use_llm: If True, use LLM for extraction (requires API key)
        conservative_on_empty: If True, return 0 when extraction fails
        
    Returns:
        (prediction, violations) tuple
    """
    # Step 1: Extract from novel
    if use_sample_data:
        facts = get_sample_facts()
        temporal = get_sample_temporal()
        causal = get_sample_causal()
    else:
        facts = extract_facts(novel_text, use_llm=use_llm)
        temporal = extract_temporal(novel_text, use_llm=use_llm)
        causal = extract_causal(novel_text, use_llm=use_llm)
    
    # FIX 5: Check for silent failure
    if not use_sample_data and conservative_on_empty:
        if len(facts) == 0 and len(temporal) == 0 and len(causal) == 0:
            # Silence ≠ consistency. If unsure → 0
            return 0, [Violation(
                rule="SYSTEM",
                description="No facts extracted from novel - conservative rejection",
                evidence_novel="[extraction failed]",
                evidence_backstory=backstory_text[:100],
                confidence="STRONG"
            )]
    
    # Step 2: Parse backstory
    claims = parse_backstory(backstory_text)
    
    # Step 3: Run the 3 rules
    violations: List[Violation] = []
    
    # Rule 1: Immutable Facts
    violations.extend(check_facts(facts, claims))
    
    # Rule 2: Temporal Impossibility
    violations.extend(check_temporal(temporal, claims))
    
    # Rule 3: Causal Exclusivity
    violations.extend(check_causal(causal, claims))
    
    # FIX 4: Deduplicate violations (AI tends to over-extract)
    violations = deduplicate_violations(violations)
    
    # Step 4: Final verdict
    prediction = decide(violations)
    
    return prediction, violations


def main():
    """CLI entry point."""
    parser = argparse.ArgumentParser(description="LLM BOND: Detect backstory contradictions")
    parser.add_argument("--novel", type=str, help="Path to novel text file")
    parser.add_argument("--backstory", type=str, help="Path to backstory file")
    parser.add_argument("--test", action="store_true", help="Run with sample test data")
    parser.add_argument("--batch", action="store_true", help="Run batch processing")
    parser.add_argument("--llm", action="store_true", help="Use LLM for extraction")
    parser.add_argument("--verbose", action="store_true", help="Show detailed report")
    
    args = parser.parse_args()
    
    if args.batch:
        # Run batch processor
        from .batch import process_batch
        process_batch(use_llm=args.llm, verbose=args.verbose or True)
        return
    
    if args.test:
        # Run test cases
        print("=" * 60)
        print("LLM BOND: THE DETECTIVE - TEST MODE")
        print("=" * 60)
        
        test_cases = [
            ("consistent_1", "Should be CONSISTENT (1)"),
            ("contradict_fact", "Should CONTRADICT (0) - sibling vs only-child"),
            ("contradict_temporal", "Should CONTRADICT (0) - event after death"),
            ("contradict_causal", "Should CONTRADICT (0) - different cause"),
        ]
        
        for key, description in test_cases:
            backstory = get_sample_backstory(key)
            if not backstory:
                continue
                
            prediction, violations = run_detection("", backstory, use_sample_data=True)
            
            print(f"\n[TEST] {key}")
            print(f"  Expected: {description}")
            print(f"  Result: {prediction}")
            
            if args.verbose and violations:
                print(format_report(violations))
        
        print("\n" + "=" * 60)
        return
    
    # Production mode
    if not args.novel or not args.backstory:
        parser.print_help()
        return
    
    # Load files
    novel_text = Path(args.novel).read_text(encoding="utf-8")
    backstory_text = Path(args.backstory).read_text(encoding="utf-8")
    
    # Run detection
    prediction, violations = run_detection(
        novel_text, backstory_text, use_llm=args.llm
    )
    
    # Output
    print(f"Prediction: {prediction}")
    
    if args.verbose:
        print("\n" + format_report(violations))


if __name__ == "__main__":
    main()
