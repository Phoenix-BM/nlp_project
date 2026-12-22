#!/usr/bin/env python3
"""Run BERTScore, ReqAlign, and question-effectiveness evaluations in one batch.

The results layout must be:
    <results-root>/<bench>/<task>/<persona>/evaluate/<timestamp>/

Ground-truth files are resolved from:
    <data-root>/<bench>/<task>/{requirements.md,atomic.json}

Examples:
    # Run all metrics
    python batch_metrics_eval.py results/gpt-5.6

    # Run only BERTScore and ReqAlign
    python batch_metrics_eval.py results/gpt-5.6 --metrics bert reqalign

    # Run only BERTScore
    python batch_metrics_eval.py results/gpt-5.6 --metrics bert

    # Select independent task ranges for all three metrics (inclusive)
    python batch_metrics_eval.py results/gpt-5.6 \
        --bench-task-range WebGen-Bench=1:100 \
        --bench-task-range gamecraft-bench=101:140 \
        --bench-task-range miniappbench=51:100

WebGen-Bench and miniappbench ranges use numeric task IDs (leading zeros allowed).
Other benches, including gamecraft-bench, use 1-based positions in each model/bench's
naturally sorted tasks with evaluation directories. A range overrides
--tasks-per-bench for that bench; other benches retain the count limit (or all
tasks if omitted).
Selection happens before metric-specific input checks and existing-output skips.

A metric is skipped when its output file already exists in the evaluation
directory (check_reqalign.json, document_similarity_bertscore.json,
check_Question_effective.json). Pass --force to recompute regardless.
"""

from __future__ import annotations

import argparse
import logging
import re
import subprocess
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Sequence

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from project_paths import project_path, use_project_root


SCRIPT_DIR = Path("evaluation")
DEFAULT_DATA_ROOT = SCRIPT_DIR.parent / "data"
NUMERIC_TASK_ID_BENCHES = {"WebGen-Bench", "miniappbench"}


def parse_bench_task_range(value: str) -> tuple[str, tuple[int, int]]:
    """Parse BENCH=START:END as inclusive task IDs or positions."""
    match = re.fullmatch(r"([^=/:\s]+)=([0-9]+):([0-9]+)", value)
    if match is None:
        raise argparse.ArgumentTypeError(
            "Expected BENCH=START:END, for example WebGen-Bench=1:100."
        )
    bench, start_text, end_text = match.groups()
    start, end = int(start_text), int(end_text)
    if start < 1 or end < start:
        raise argparse.ArgumentTypeError("Task ranges require 1 <= START <= END.")
    return bench, (start, end)


def parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)

    parser.add_argument(
        "results_root",
        type=project_path,
        help="For example: results/gpt-5.6",
    )

    parser.add_argument(
        "--data-root",
        type=project_path,
        default=DEFAULT_DATA_ROOT,
        help=f"Ground-truth data root (default: {DEFAULT_DATA_ROOT})",
    )

    parser.add_argument(
        "--log-dir",
        type=project_path,
        default=SCRIPT_DIR / "logs",
        help="Directory for timestamped batch logs.",
    )

    parser.add_argument(
        "--metrics",
        nargs="+",
        choices=["bert", "reqalign", "question"],
        default=["bert", "reqalign", "question"],
        help=(
            "Metrics to run. "
            "Choices: bert, reqalign, question. "
            "Default: all three."
        ),
    )

    parser.add_argument(
        "--model",
        default="deepseek-v4.1-flash",
        help=(
            "Chat Completions model used by question effectiveness "
            "(default: deepseek-v4.1-flash)."
        ),
    )

    parser.add_argument(
        "--tasks-per-bench",
        type=int,
        default=None,
        help=(
            "Process only the first N naturally sorted tasks for each model/bench "
            "without an explicit --bench-task-range (default: no limit)."
        ),
    )

    parser.add_argument(
        "--benches",
        nargs="+",
        help="Only evaluate these benchmark directory names (default: all benches).",
    )

    parser.add_argument(
        "--bench-task-range",
        action="append",
        type=parse_bench_task_range,
        default=[],
        metavar="BENCH=START:END",
        help=(
            "Inclusive numeric task IDs for WebGen-Bench/miniappbench; "
            "1-based naturally sorted task positions for other benches. "
            "Repeat for different benches. "
            "Overrides --tasks-per-bench for the named bench."
        ),
    )

    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Validate paths without running evaluations.",
    )

    parser.add_argument(
        "--force",
        action="store_true",
        help=(
            "Re-run a metric even when its output file already exists. "
            "By default an existing output file causes that metric to be skipped."
        ),
    )

    args = parser.parse_args(argv)
    args.bench_task_ranges = {}
    for bench, task_range in args.bench_task_range:
        if bench in args.bench_task_ranges:
            parser.error(f"Duplicate --bench-task-range for {bench}.")
        args.bench_task_ranges[bench] = task_range
    return args


def natural_sort_key(value: str) -> tuple[tuple[int, int | str], ...]:
    """Sort numeric task names numerically while supporting arbitrary task names."""
    return tuple(
        (0, int(part)) if part.isdigit() else (1, part.casefold())
        for part in re.split(r"(\d+)", value)
        if part
    )


def eval_group_and_task(eval_dir: Path) -> tuple[tuple[str, str], str]:
    """Return ((model, bench), task) from an evaluation directory."""
    if eval_dir.parent.name != "evaluate":
        raise ValueError(f"Unexpected evaluation path layout: {eval_dir}")

    persona_dir = eval_dir.parent.parent
    task_dir = persona_dir.parent
    bench_dir = task_dir.parent
    model_dir = bench_dir.parent
    if not model_dir.name or not bench_dir.name or not task_dir.name:
        raise ValueError(f"Unexpected evaluation path layout: {eval_dir}")
    return (model_dir.name, bench_dir.name), task_dir.name


def discover_eval_dirs(
    results_root: Path,
    tasks_per_bench: int | None = None,
    require_qa_pair: bool = False,
    bench_task_ranges: dict[str, tuple[int, int]] | None = None,
    benches: Sequence[str] | None = None,
) -> list[Path]:
    bench_task_ranges = bench_task_ranges or {}
    all_eval_dirs = sorted(
        path
        for path in results_root.glob("**/evaluate/*")
        if path.is_dir()
    )
    if benches is not None:
        all_eval_dirs = [
            path for path in all_eval_dirs
            if eval_group_and_task(path)[0][1] in benches
        ]

    selected_eval_dirs = all_eval_dirs
    if tasks_per_bench is not None or bench_task_ranges:
        tasks_by_group: dict[tuple[str, str], set[str]] = defaultdict(set)
        eval_locations: list[tuple[Path, tuple[str, str], str]] = []
        for path in all_eval_dirs:
            try:
                group, task = eval_group_and_task(path)
            except ValueError as error:
                logging.warning("%s", error)
                continue
            tasks_by_group[group].add(task)
            eval_locations.append((path, group, task))

        unknown_benches = set(bench_task_ranges) - {
            bench for _, bench in tasks_by_group
        }
        if unknown_benches:
            raise ValueError(
                "No evaluation directories found for requested bench(es): "
                + ", ".join(sorted(unknown_benches))
            )

        selected_tasks = {}
        for group, tasks in tasks_by_group.items():
            ordered_tasks = sorted(tasks, key=natural_sort_key)
            task_range = bench_task_ranges.get(group[1])
            if task_range is None:
                selected = ordered_tasks[:tasks_per_bench]
            else:
                start, end = task_range
                if group[1] in NUMERIC_TASK_ID_BENCHES:
                    selected = [
                        task for task in ordered_tasks
                        if task.isdecimal() and start <= int(task) <= end
                    ]
                    range_mode = "numeric task IDs, inclusive"
                else:
                    selected = ordered_tasks[start - 1:end]
                    range_mode = "task positions, 1-based, inclusive"
                logging.info(
                    "Task range for %s/%s: %d-%d (%s; %d tasks available)",
                    *group, start, end, range_mode, len(ordered_tasks),
                )
                if not selected:
                    logging.warning("Task range selects no tasks for %s/%s.", *group)
            selected_tasks[group] = set(selected)
        for (model, bench), tasks in sorted(selected_tasks.items()):
            logging.info(
                "Selected tasks for %s/%s: %s",
                model,
                bench,
                ", ".join(sorted(tasks, key=natural_sort_key)),
            )

        selected_eval_dirs = [
            path
            for path, group, task in eval_locations
            if task in selected_tasks[group]
        ]

    if require_qa_pair:
        selected_eval_dirs = [
            path for path in selected_eval_dirs if (path / "QA_pair.json").is_file()
        ]
    return selected_eval_dirs


def task_sources(eval_dir: Path, data_root: Path) -> tuple[Path, Path]:
    """Resolve benchmark/task sources regardless of the selected results subtree."""

    if eval_dir.parent.name != "evaluate":
        raise ValueError(f"Unexpected evaluation path layout: {eval_dir}")

    persona_dir = eval_dir.parent.parent
    task_dir = persona_dir.parent
    bench_dir = task_dir.parent

    if not persona_dir.name or not task_dir.name or not bench_dir.name:
        raise ValueError(f"Unexpected evaluation path layout: {eval_dir}")

    source_dir = data_root / bench_dir.name / task_dir.name

    return (
        source_dir / "requirements.md",
        source_dir / "atomic.json",
    )


def configure_logging(log_dir: Path) -> Path:
    log_dir.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    log_path = log_dir / f"batch_metrics_eval_{timestamp}.log"

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
        handlers=[
            logging.FileHandler(log_path, encoding="utf-8"),
            logging.StreamHandler(),
        ],
    )

    return log_path


def run_step(
    name: str,
    command: list[str],
    eval_dir: Path,
) -> bool:
    logging.info("Starting %s: %s", name, eval_dir)
    logging.info("Command: %s", " ".join(command))

    result = subprocess.run(
        command,
        text=True,
        capture_output=True,
    )

    if result.stdout.strip():
        logging.info(
            "%s stdout:\n%s",
            name,
            result.stdout.strip(),
        )

    if result.stderr.strip():
        logging.warning(
            "%s stderr:\n%s",
            name,
            result.stderr.strip(),
        )

    if result.returncode:
        logging.error(
            "%s failed with exit code %d: %s",
            name,
            result.returncode,
            eval_dir,
        )
        return False

    logging.info("%s completed: %s", name, eval_dir)

    return True


def main(argv: Sequence[str] | None = None) -> int:
    use_project_root()
    args = parse_args(argv)

    results_root = project_path(args.results_root)
    data_root = project_path(args.data_root)
    log_path = configure_logging(
        project_path(args.log_dir)
    )

    logging.info("Selected metrics: %s", ", ".join(args.metrics))

    if args.tasks_per_bench is not None and args.tasks_per_bench < 1:
        logging.error("--tasks-per-bench must be at least 1.")
        return 1

    if not results_root.is_dir():
        logging.error(
            "Missing results root: %s",
            results_root,
        )
        return 1

    if not data_root.is_dir():
        logging.error(
            "Missing data root: %s",
            data_root,
        )
        return 1

    question_only = set(args.metrics) == {"question"}
    try:
        eval_dirs = discover_eval_dirs(
            results_root,
            tasks_per_bench=args.tasks_per_bench,
            require_qa_pair=question_only,
            bench_task_ranges=args.bench_task_ranges,
            benches=args.benches,
        )
    except ValueError as error:
        logging.error("%s", error)
        return 1

    logging.info("Log file: %s", log_path)
    if "question" in args.metrics:
        logging.info("Question effectiveness model: %s", args.model)
    if args.tasks_per_bench is not None:
        logging.info(
            "Task limit per model/bench without an explicit range: %d",
            args.tasks_per_bench,
        )
    logging.info(
        "Discovered %d evaluation directories.",
        len(eval_dirs),
    )

    if not eval_dirs:
        logging.error(
            "No evaluation directories found under: %s",
            results_root,
        )
        return 1

    failures: list[str] = []
    skipped = 0

    for index, eval_dir in enumerate(eval_dirs, start=1):
        logging.info(
            "[%d/%d] Processing: %s",
            index,
            len(eval_dirs),
            eval_dir,
        )

        # Generated requirement document
        generated_prd = eval_dir / "final_requirements.md"
        qa_pair_path = eval_dir / "QA_pair.json"
        question_applicable = "question" in args.metrics and qa_pair_path.is_file()

        if not generated_prd.is_file():
            failure = f"Missing generated PRD: {generated_prd}"
            failures.append(failure)
            logging.error("%s", failure)
            continue

        try:
            reference_path, atomic_path = task_sources(
                eval_dir,
                data_root,
            )
        except ValueError as error:
            failures.append(str(error))
            logging.error("%s", error)
            continue

        # ------------------------------------------------------------
        # Check only the ground-truth files needed by selected metrics
        # ------------------------------------------------------------

        required_paths: list[Path] = []

        # BERTScore needs requirements.md
        if "bert" in args.metrics:
            required_paths.append(reference_path)

        # ReqAlign and question-effectiveness need atomic.json
        if (
            "reqalign" in args.metrics
            or question_applicable
        ):
            required_paths.append(atomic_path)

        missing_source = False

        for required_path in required_paths:
            if not required_path.is_file():
                failure = (
                    f"Missing ground-truth input: {required_path}"
                )
                failures.append(failure)
                logging.error("%s", failure)
                missing_source = True

        if missing_source:
            continue

        if "bert" in args.metrics:
            logging.info(
                "Reference requirements: %s",
                reference_path,
            )

        if (
            "reqalign" in args.metrics
            or question_applicable
        ):
            logging.info(
                "Atomic requirements: %s",
                atomic_path,
            )

        if args.dry_run:
            continue

        # ------------------------------------------------------------
        # Construct only the selected evaluation steps
        # ------------------------------------------------------------

        # Each step carries the artifact it produces so an existing result
        # can be reused instead of paying for another CLI run.
        steps: list[tuple[str, list[str], Path]] = []

        if "bert" in args.metrics:
            bert_output = (
                eval_dir / "document_similarity_bertscore.json"
            )
            steps.append(
                (
                    "BERTScore",
                    [
                        sys.executable,
                        str(
                            SCRIPT_DIR
                            / "document_similarity.py"
                        ),
                        str(generated_prd),
                        str(reference_path),
                        "--bertscore-only",
                        "--output-json",
                        "--output-path",
                        str(bert_output),
                    ],
                    bert_output,
                )
            )

        if "reqalign" in args.metrics:
            steps.append(
                (
                    "ReqAlign",
                    [
                        sys.executable,
                        str(
                            SCRIPT_DIR
                            / "reqalign_eval.py"
                        ),
                        str(eval_dir),
                        "--atomic-path",
                        str(atomic_path),
                    ],
                    eval_dir / "check_reqalign.json",
                )
            )

        if question_applicable:
            steps.append(
                (
                    "question effectiveness",
                    [
                        sys.executable,
                        str(
                            SCRIPT_DIR
                            / "question_effective_eval.py"
                        ),
                        str(eval_dir),
                        "--atomic-path",
                        str(atomic_path),
                        "--model",
                        args.model,
                    ],
                    eval_dir / "check_Question_effective.json",
                )
            )
        elif "question" in args.metrics:
            skipped += 1
            logging.info(
                "Skipping question effectiveness (QA_pair.json does not exist): %s",
                eval_dir,
            )

        # ------------------------------------------------------------
        # Run selected metrics
        # ------------------------------------------------------------

        for name, command, output_path in steps:
            if not args.force and output_path.is_file():
                skipped += 1
                logging.info(
                    "Skipping %s (output already exists): %s",
                    name,
                    output_path,
                )
                continue

            if not run_step(
                name,
                command,
                eval_dir,
            ):
                failures.append(
                    f"{name}: {eval_dir}"
                )

    if args.dry_run:
        logging.info(
            "Dry run complete; no evaluations were run."
        )

    logging.info(
        "Batch complete: %d failures, %d skipped (use --force to re-run).",
        len(failures),
        skipped,
    )

    for failure in failures:
        logging.error(
            "Failure: %s",
            failure,
        )

    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
