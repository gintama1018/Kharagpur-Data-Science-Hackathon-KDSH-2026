"""
Batch Processor
===============
Process multiple backstories against novels.
Output: results.csv
"""

import csv
import json
from pathlib import Path
from typing import List, Dict, Optional
from dataclasses import dataclass
from datetime import datetime

from .main import run_detection
from .pathway_loader import get_loader, DocumentLoader
from .verdict import Violation


@dataclass
class BatchResult:
    """Result for a single backstory."""
    story_id: str
    novel_id: str
    prediction: int
    expected: Optional[int]
    correct: Optional[bool]
    violations: List[Violation]
    processing_time: float


def process_batch(
    backstories_dir: str = "data/backstories",
    novels_dir: str = "data/novels",
    output_file: str = "results.csv",
    use_llm: bool = False,  # Default to regex for speed
    verbose: bool = True
) -> List[BatchResult]:
    """
    Process all backstories in directory.
    
    Args:
        backstories_dir: Directory with backstory JSON files
        novels_dir: Directory with novel text files
        output_file: Output CSV path
        use_llm: Whether to use LLM for extraction
        verbose: Print progress
        
    Returns:
        List of batch results
    """
    loader = DocumentLoader(novels_dir)
    backstories_path = Path(backstories_dir)
    results: List[BatchResult] = []
    
    # Find all backstory files
    backstory_files = list(backstories_path.glob("*.json"))
    
    if verbose:
        print(f"Found {len(backstory_files)} backstories to process")
        print("=" * 60)
    
    # Cache novel extractions
    novel_cache: Dict[str, tuple] = {}
    
    for bs_file in backstory_files:
        start_time = datetime.now()
        
        # Load backstory
        try:
            bs_data = json.loads(bs_file.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            print(f"Error: Could not parse {bs_file.name}")
            continue
        
        story_id = bs_data.get("story_id", bs_file.stem)
        novel_id = bs_data.get("novel_id", "sample_novel")
        backstory_text = bs_data.get("backstory", bs_data.get("text", ""))
        expected = bs_data.get("expected")
        
        # Load novel
        try:
            novel_text = loader.load_novel(novel_id)
        except FileNotFoundError:
            print(f"Error: Novel not found: {novel_id}")
            continue
        
        # Run detection
        prediction, violations = run_detection(
            novel_text=novel_text,
            backstory_text=backstory_text,
            use_sample_data=False,
            use_llm=use_llm
        )
        
        processing_time = (datetime.now() - start_time).total_seconds()
        
        # Check if correct
        correct = None
        if expected is not None:
            correct = (prediction == expected)
        
        result = BatchResult(
            story_id=story_id,
            novel_id=novel_id,
            prediction=prediction,
            expected=expected,
            correct=correct,
            violations=violations,
            processing_time=processing_time
        )
        results.append(result)
        
        if verbose:
            status = "✅" if correct else ("❌" if correct is False else "?")
            print(f"{status} {story_id}: prediction={prediction}, expected={expected}")
            if violations:
                for v in violations:
                    print(f"    → {v.rule}: {v.description[:50]}...")
    
    # Write results to CSV
    _write_results_csv(results, output_file)
    
    if verbose:
        print("=" * 60)
        _print_summary(results)
    
    return results


def _write_results_csv(results: List[BatchResult], output_file: str) -> None:
    """Write results to CSV file."""
    with open(output_file, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["story_id", "prediction"])
        
        for result in results:
            writer.writerow([result.story_id, result.prediction])
    
    print(f"\nResults written to: {output_file}")


def _print_summary(results: List[BatchResult]) -> None:
    """Print summary statistics."""
    total = len(results)
    with_expected = [r for r in results if r.expected is not None]
    correct = sum(1 for r in with_expected if r.correct)
    
    print(f"Total processed: {total}")
    
    if with_expected:
        accuracy = correct / len(with_expected) * 100
        print(f"Accuracy: {correct}/{len(with_expected)} ({accuracy:.1f}%)")
    
    # Count by prediction
    contradictions = sum(1 for r in results if r.prediction == 0)
    consistent = sum(1 for r in results if r.prediction == 1)
    print(f"Predictions: {contradictions} contradictions, {consistent} consistent")
    
    # Average processing time
    avg_time = sum(r.processing_time for r in results) / total if total else 0
    print(f"Avg processing time: {avg_time:.2f}s")


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Batch process backstories")
    parser.add_argument("--backstories", default="data/backstories", help="Backstories directory")
    parser.add_argument("--novels", default="data/novels", help="Novels directory")
    parser.add_argument("--output", default="results.csv", help="Output CSV file")
    parser.add_argument("--llm", action="store_true", help="Use LLM for extraction")
    parser.add_argument("--quiet", action="store_true", help="Minimal output")
    
    args = parser.parse_args()
    
    process_batch(
        backstories_dir=args.backstories,
        novels_dir=args.novels,
        output_file=args.output,
        use_llm=args.llm,
        verbose=not args.quiet
    )
