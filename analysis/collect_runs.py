#!/usr/bin/env python3
"""Collect raw run directories into compact tables.

Input layout (written by conversation/run_dialogue_chat.py and evaluation/*.py):

    <results_root>/<model>/gamecraft-bench/<task>/<condition>/evaluate/<UTC timestamp>/
        run_config.json  usage_metrics.json  final_requirements.md
        check_coverage.json                  # judge label for every reference item
                                             # (current reqalign_eval.py names it check_reqalign.json)
        check_Question_effective.json        # judge label for every clarification question

Outputs (written to --out, default results):

    runs.csv          one row per (model, task, condition)
    questions.csv     one row per clarification question
    labels.jsonl      per run: label string over the reference checklist and the items
                      that were clarified in the dialogue

Only the standard library is used so the script runs anywhere.
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from pathlib import Path

MODELS = ["glm-5.3", "deepseek-v4-pro", "qwen3-235b-a22b"]
CONDITIONS = ["direct", "expert", "vague", "changer"]
BENCH = "gamecraft-bench"
USER_COMPLETE_MARKER = "[[USER_REQUIREMENTS_DIALOGUE_COMPLETE::4D91B8E7]]"
LABEL_CODE = {"fully_covered": "c", "missing": "m", "violated": "v"}
COVERAGE_FILES = ("check_coverage.json", "check_reqalign.json")
ATOMIC_ID = re.compile(r"^R(\d+)\.A(\d+)$")


def load_json(path: Path):
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def pick_run_dir(evaluate_dir: Path):
    """Return (run_dir, number_of_run_dirs). A finished run holds final_requirements.md."""
    if not evaluate_dir.is_dir():
        return None, 0
    run_dirs = sorted(p for p in evaluate_dir.iterdir() if p.is_dir())
    finished = [p for p in run_dirs if (p / "final_requirements.md").is_file()]
    return (finished[-1] if finished else None), len(run_dirs)


def coverage_labels(path: Path):
    """Flatten check_coverage.json into ({atomic_id: code}, ordered code string)."""
    by_id, ordered = {}, []
    for i, requirement_set in enumerate(load_json(path), start=1):
        for j, item in enumerate(requirement_set.get("coverage", []), start=1):
            code = LABEL_CODE.get(item.get("label"), "?")
            by_id[f"R{i}.A{j}"] = code
            ordered.append(code)
    return by_id, "".join(ordered)


def count_clarification_rounds(run_dir: Path, sim_calls: int) -> int:
    """Rounds in which the simulator actually answered.

    Under the user-terminated protocol the last simulator call only emits the
    completion marker, so it is not counted as a clarification round.
    """
    last = run_dir / f"user-simulator-{sim_calls}.txt"
    if sim_calls > 0 and last.is_file():
        if USER_COMPLETE_MARKER in last.read_text(encoding="utf-8", errors="replace"):
            return sim_calls - 1
    return sim_calls


def collect(results_root: Path, data_root: Path, out_dir: Path) -> int:
    run_rows, question_rows, label_rows, problems = [], [], [], []
    tasks = sorted(p.name for p in (data_root / BENCH).iterdir() if p.is_dir())

    for model in MODELS:
        for task in tasks:
            n_reference = sum(
                len(s["atomic"]) for s in load_json(data_root / BENCH / task / "atomic.json")
            )
            for condition in CONDITIONS:
                key = f"{model}/{task}/{condition}"
                run_dir, n_dirs = pick_run_dir(results_root / model / BENCH / task / condition / "evaluate")
                if run_dir is None:
                    problems.append(f"missing run: {key}")
                    continue

                config = load_json(run_dir / "run_config.json")
                usage = load_json(run_dir / "usage_metrics.json")["totals"]
                assistant, simulator = usage["requirement_assistant"], usage["user_simulator"]
                document = (run_dir / "final_requirements.md").read_text(encoding="utf-8", errors="replace")

                row = {
                    "model": model,
                    "task": task,
                    "genre": task.split("-")[0],
                    "condition": condition,
                    "n_run_dirs": n_dirs,
                    "assistant_model": config.get("assistant_model"),
                    "assistant_temperature": config.get("assistant_temperature"),
                    "user_model": config.get("user_model") if condition != "direct" else "",
                    "user_temperature": config.get("user_temperature") if condition != "direct" else "",
                    "termination_policy": config.get("termination_policy"),
                    "assistant_calls": assistant["calls"],
                    "assistant_prompt_tokens": assistant["prompt_tokens"],
                    "assistant_completion_tokens": assistant["completion_tokens"],
                    "simulator_calls": simulator["calls"],
                    "simulator_prompt_tokens": simulator["prompt_tokens"],
                    "simulator_completion_tokens": simulator["completion_tokens"],
                    "assistant_elapsed_ms": assistant["elapsed_ms"],
                    "simulator_elapsed_ms": simulator["elapsed_ms"],
                    "rounds": count_clarification_rounds(run_dir, simulator["calls"]),
                    "forced_summary": int((run_dir / "assistant-final.txt").is_file()),
                    "doc_words": len(document.split()),
                    "n_reference_items": n_reference,
                }

                # Document quality: judge labels over the reference checklist.
                labels_by_id, label_string = {}, ""
                coverage_path = next(
                    (run_dir / n for n in COVERAGE_FILES if (run_dir / n).is_file()), run_dir / COVERAGE_FILES[0]
                )
                if coverage_path.is_file():
                    labels_by_id, label_string = coverage_labels(coverage_path)
                    if len(label_string) != n_reference:
                        problems.append(f"checklist length mismatch: {key} {len(label_string)} vs {n_reference}")
                    if "?" in label_string:
                        problems.append(f"unknown label: {key}")
                    row.update(
                        n_items=len(label_string),
                        n_covered=label_string.count("c"),
                        n_missing=label_string.count("m"),
                        n_violated=label_string.count("v"),
                    )
                else:
                    problems.append(f"missing check_coverage.json: {key}")

                # Clarification process: judge labels over every question.
                clarified = set()
                if condition != "direct":
                    question_path = run_dir / "check_Question_effective.json"
                    if question_path.is_file():
                        questions = load_json(question_path).get("questions", [])
                        for q in questions:
                            ids = [a.get("atomic_id") for a in q.get("covered_atomic_requirements", [])]
                            ids = [i for i in ids if isinstance(i, str) and ATOMIC_ID.match(i)]
                            clarified.update(ids)
                            question_rows.append(
                                {
                                    "model": model,
                                    "task": task,
                                    "condition": condition,
                                    "round": q.get("round"),
                                    "question_id": q.get("question_id"),
                                    "effective": int(bool(q.get("is_effective_question"))),
                                    "n_clarified": len(ids),
                                }
                            )
                        row.update(
                            n_questions=len(questions),
                            n_effective=sum(bool(q.get("is_effective_question")) for q in questions),
                            sum_clarified=sum(
                                len([a for a in q.get("covered_atomic_requirements", [])
                                     if isinstance(a.get("atomic_id"), str) and ATOMIC_ID.match(a["atomic_id"])])
                                for q in questions
                            ),
                            unique_clarified=len(clarified),
                        )
                    else:
                        problems.append(f"missing check_Question_effective.json: {key}")

                    if labels_by_id:
                        final = [labels_by_id.get(i, "?") for i in clarified]
                        row.update(
                            clarified_covered=final.count("c"),
                            clarified_missing=final.count("m"),
                            clarified_violated=final.count("v"),
                        )

                if condition == "changer":
                    audit_path = run_dir / "mind_changes.json"
                    if audit_path.is_file():
                        points = load_json(audit_path).get("change_points", [])
                        row.update(
                            change_points=len(points),
                            change_points_corrected=sum(p.get("status") == "corrected" for p in points),
                        )

                run_rows.append(row)
                label_rows.append(
                    {"model": model, "task": task, "condition": condition,
                     "labels": label_string, "clarified": sorted(clarified)}
                )

    out_dir.mkdir(parents=True, exist_ok=True)
    run_fields = []
    for row in run_rows:
        for field in row:
            if field not in run_fields:
                run_fields.append(field)
    with (out_dir / "runs.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=run_fields, restval="")
        writer.writeheader()
        writer.writerows(run_rows)
    with (out_dir / "questions.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(question_rows[0]))
        writer.writeheader()
        writer.writerows(question_rows)
    with (out_dir / "labels.jsonl").open("w", encoding="utf-8") as handle:
        for row in label_rows:
            handle.write(json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n")

    print(f"runs: {len(run_rows)}  questions: {len(question_rows)}  problems: {len(problems)}")
    for problem in problems[:40]:
        print("  -", problem)
    (out_dir / "collection_problems.txt").write_text("\n".join(problems) + ("\n" if problems else ""), encoding="utf-8")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("results_root", type=Path, help="Directory that holds one folder per evaluated model.")
    parser.add_argument("--data-root", type=Path, default=Path("data"),
                        help="Directory that holds gamecraft-bench.")
    parser.add_argument("--out", type=Path, default=Path("results"))
    args = parser.parse_args()
    return collect(args.results_root, args.data_root, args.out)


if __name__ == "__main__":
    sys.exit(main())
