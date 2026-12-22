#!/usr/bin/env python3
"""Executable check on the judge: is the evidence it quotes really in the document?

The judge must quote the document verbatim whenever it labels a reference item as
covered or contradicted. This script looks every quote up in the judged document
after normalising whitespace, typographic quotes and Markdown markup. It reads the
raw run folders.

    python analysis/check_judge_evidence.py <results_root>
"""

from __future__ import annotations

import argparse
import collections
import json
import re
from pathlib import Path

MODELS = ["glm-5.3", "deepseek-v4-pro", "qwen3-235b-a22b"]
BENCH = "gamecraft-bench"
COVERAGE_FILES = ("check_coverage.json", "check_reqalign.json")


def normalise(text: str) -> str:
    for a, b in (("’", "'"), ("‘", "'"), ("“", '"'), ("”", '"'), ("–", "-"), ("—", "-")):
        text = text.replace(a, b)
    text = re.sub(r"[*_`#>|]", " ", text)
    return re.sub(r"\s+", " ", text).strip().lower()


def fragments(evidence: str) -> list:
    """A quote may join several passages with line breaks or ellipses."""
    parts = re.split(r"\n+|\s*\.\.\.\s*|\s*…\s*|\s*\[\.\.\.\]\s*", evidence)
    cleaned = (normalise(p).strip(" .;,:\"'-") for p in parts)
    return [p for p in cleaned if len(p) >= 8]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("results_root", type=Path)
    parser.add_argument("--out", type=Path, default=Path("results/judge_evidence.json"))
    args = parser.parse_args()

    total, grounded, partial, empty = (collections.Counter() for _ in range(4))
    missing_with_evidence = n_missing = 0
    for model in MODELS:
        for evaluate_dir in sorted((args.results_root / model / BENCH).glob("*/*/evaluate")):
            runs = [p for p in sorted(evaluate_dir.iterdir()) if (p / "final_requirements.md").is_file()]
            if not runs:
                continue
            run = runs[-1]
            coverage = next((run / n for n in COVERAGE_FILES if (run / n).is_file()), None)
            if coverage is None:
                continue
            document = normalise((run / "final_requirements.md").read_text(encoding="utf-8", errors="replace"))
            for requirement_set in json.loads(coverage.read_text(encoding="utf-8")):
                for item in requirement_set["coverage"]:
                    label, evidence = item["label"], item.get("evidence") or ""
                    if label == "missing":
                        n_missing += 1
                        missing_with_evidence += bool(evidence.strip())
                        continue
                    total[label] += 1
                    parts = fragments(evidence)
                    if not parts:
                        empty[label] += 1
                        continue
                    hits = [p in document for p in parts]
                    grounded[label] += all(hits)
                    partial[label] += any(hits) and not all(hits)

    report = {"missing_labels": n_missing, "missing_labels_with_evidence": missing_with_evidence}
    for label in sorted(total):
        report[label] = {
            "n": total[label],
            "quote_found_verbatim": grounded[label] / total[label],
            "quote_partly_found": partial[label] / total[label],
            "no_quote_given": empty[label] / total[label],
        }
        print(f"{label:<14} n={total[label]:>6}  quote found {grounded[label] / total[label]:.3f}  "
              f"partly {partial[label] / total[label]:.3f}  none given {empty[label] / total[label]:.4f}")
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
