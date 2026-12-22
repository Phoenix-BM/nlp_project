#!/usr/bin/env python3
"""Draw a blinded sample of judge decisions for a second-rater audit.

The sample covers every (model, condition) cell with the same number of documents.
Documents are copied under anonymous names so that the rater sees neither the
model nor the condition. Judge labels go to a separate key file.

    python analysis/make_audit_sample.py <results_root> --pack <dir> --key <file>
"""

from __future__ import annotations

import argparse
import csv
import json
import random
import shutil
from pathlib import Path

MODELS = ["glm-5.3", "deepseek-v4-pro", "qwen3-235b-a22b"]
CONDITIONS = ["direct", "expert", "vague", "changer"]
BENCH = "gamecraft-bench"
PER_LABEL = {"fully_covered": 3, "missing": 3, "violated": 2}


def finished_run(evaluate_dir: Path) -> Path:
    runs = [p for p in sorted(evaluate_dir.iterdir()) if (p / "final_requirements.md").is_file()]
    return runs[-1]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("results_root", type=Path)
    parser.add_argument("--pack", type=Path, required=True, help="Output folder for the blinded pack.")
    parser.add_argument("--key", type=Path, required=True, help="Output CSV that holds the judge labels.")
    parser.add_argument("--docs-per-cell", type=int, default=3)
    parser.add_argument("--seed", type=int, default=2026)
    args = parser.parse_args()

    rng = random.Random(args.seed)
    tasks = sorted(p.name for p in (args.results_root / MODELS[0] / BENCH).iterdir() if p.is_dir())
    cells = [(m, c) for m in MODELS for c in CONDITIONS]
    # A different task for every document, so the sample spans 36 distinct games.
    chosen_tasks = rng.sample(tasks, len(cells) * args.docs_per_cell)

    documents = []
    for index, (model, condition) in enumerate(cells):
        for task in chosen_tasks[index * args.docs_per_cell:(index + 1) * args.docs_per_cell]:
            documents.append((model, condition, task))
    rng.shuffle(documents)

    docs_dir = args.pack / "docs"
    docs_dir.mkdir(parents=True, exist_ok=True)
    item_rows, key_rows = [], []
    for number, (model, condition, task) in enumerate(documents, start=1):
        doc_id = f"D{number:02d}"
        run_dir = finished_run(args.results_root / model / BENCH / task / condition / "evaluate")
        shutil.copyfile(run_dir / "final_requirements.md", docs_dir / f"{doc_id}.md")

        pool = {label: [] for label in PER_LABEL}
        coverage_file = next(run_dir / n for n in ("check_coverage.json", "check_reqalign.json") if (run_dir / n).is_file())
        for i, requirement_set in enumerate(json.loads(coverage_file.read_text(encoding="utf-8")), 1):
            for j, item in enumerate(requirement_set["coverage"], 1):
                if item["label"] in pool:
                    pool[item["label"]].append((f"R{i}.A{j}", requirement_set["requirement"], item))
        picked = []
        for label, quota in PER_LABEL.items():
            picked += rng.sample(pool[label], min(quota, len(pool[label])))
        rng.shuffle(picked)

        for k, (atomic_id, parent, item) in enumerate(picked, start=1):
            audit_id = f"{doc_id}-{k}"
            item_rows.append(
                {"audit_id": audit_id, "document": f"docs/{doc_id}.md",
                 "reference_item": item["atomic_requirement"], "parent_requirement": parent,
                 "rater_label": "", "rater_note": ""}
            )
            key_rows.append(
                {"audit_id": audit_id, "model": model, "condition": condition, "task": task,
                 "atomic_id": atomic_id, "judge_label": item["label"], "judge_evidence": item.get("evidence", "")}
            )

    with (args.pack / "items.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(item_rows[0]))
        writer.writeheader()
        writer.writerows(item_rows)
    args.key.parent.mkdir(parents=True, exist_ok=True)
    with args.key.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(key_rows[0]))
        writer.writeheader()
        writer.writerows(key_rows)

    counts = {}
    for row in key_rows:
        counts[row["judge_label"]] = counts.get(row["judge_label"], 0) + 1
    print(f"documents: {len(documents)}  items: {len(item_rows)}  judge labels: {counts}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
