#!/usr/bin/env python3
"""Run pair_QA_chat.py for each completed, unprocessed evaluation directory."""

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


DEFAULT_MODEL = "deepseek-v4.1-flash"


def parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "results_root",
        type=project_path,
        help="Project-relative root to scan, e.g. results/gpt-5.6-sol.",
    )
    parser.add_argument(
        "--log-dir",
        type=project_path,
        default=Path("evaluation/logs"),
        help="Project-relative directory for batch logs (default: evaluation/logs).",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="List discovered directories without running pair_QA_chat.py.",
    )
    parser.add_argument(
        "--model",
        default=DEFAULT_MODEL,
        help=f"Chat Completions model ID (default: {DEFAULT_MODEL}).",
    )
    parser.add_argument(
        "--max-retries",
        type=int,
        default=3,
        help="Attempts per conversation round before giving up (default: 3).",
    )
    parser.add_argument(
        "--benches",
        nargs="+",
        help="Only process these benchmark directory names (default: all benches).",
    )
    parser.add_argument(
        "--task-ids",
        type=int,
        nargs="+",
        help="Select numeric task IDs, ignoring leading zeros; cannot combine with count/position limits.",
    )
    parser.add_argument(
        "--tasks-per-bench",
        type=int,
        default=None,
        help=(
            "Process only the first N naturally sorted tasks for each model/bench "
            "(default: no limit)."
        ),
    )
    parser.add_argument(
        "--task-start",
        type=int,
        default=None,
        help=(
            "Start position (1-based, inclusive) in the naturally sorted task list "
            "for each model/bench (default: first task)."
        ),
    )
    parser.add_argument(
        "--task-end",
        type=int,
        default=None,
        help=(
            "End position (1-based, inclusive) in the naturally sorted task list "
            "for each model/bench (default: last task)."
        ),
    )
    return parser.parse_args(argv)


def is_evaluation_directory(path: Path) -> bool:
    """Return whether a directory has complete inputs and no existing QA output."""
    return (
        path.is_dir()
        and any(path.glob("assistant-*.txt"))
        and any(path.glob("user-simulator-*.txt"))
        and (path / "final_requirements.md").is_file()
        and not (path / "QA_pair.json").exists()
    )


def natural_sort_key(value: str) -> tuple[tuple[int, int | str], ...]:
    """Sort numeric task names numerically while supporting arbitrary task names."""
    return tuple(
        (0, int(part)) if part.isdigit() else (1, part.casefold())
        for part in re.split(r"(\d+)", value)
        if part
    )


def discover_evaluation_directories(
    results_root: Path,
    tasks_per_bench: int | None = None,
    task_start: int | None = None,
    task_end: int | None = None,
    benches: Sequence[str] | None = None,
    task_ids: Sequence[int] | None = None,
) -> list[Path]:
    all_eval_dirs = sorted(
        path for path in results_root.glob("**/evaluate/*") if path.is_dir()
    )
    if benches is not None:
        all_eval_dirs = [path for path in all_eval_dirs if path.parents[3].name in benches]
    if task_ids is not None:
        return [
            path for path in all_eval_dirs
            if path.parents[2].name.isdecimal()
            and int(path.parents[2].name) in task_ids
            and is_evaluation_directory(path)
        ]
    if tasks_per_bench is None and task_start is None and task_end is None:
        return [path for path in all_eval_dirs if is_evaluation_directory(path)]

    tasks_by_group: dict[tuple[str, str], set[str]] = defaultdict(set)
    eval_locations: list[tuple[Path, tuple[str, str], str]] = []
    for path in all_eval_dirs:
        if path.parent.name != "evaluate":
            logging.warning("Skipping unexpected evaluation path: %s", path)
            continue

        persona_dir = path.parent.parent
        task_dir = persona_dir.parent
        bench_dir = task_dir.parent
        model_dir = bench_dir.parent
        if not model_dir.name or not bench_dir.name or not task_dir.name:
            logging.warning("Skipping unexpected evaluation path: %s", path)
            continue

        group = (model_dir.name, bench_dir.name)
        tasks_by_group[group].add(task_dir.name)
        eval_locations.append((path, group, task_dir.name))

    selected_tasks: dict[tuple[str, str], set[str]] = {}
    for group, tasks in tasks_by_group.items():
        sorted_tasks = sorted(tasks, key=natural_sort_key)
        if tasks_per_bench is not None:
            selected = sorted_tasks[:tasks_per_bench]
        else:
            start_index = (task_start or 1) - 1
            # Python's exclusive slice end equals the requested 1-based,
            # inclusive task_end.
            selected = sorted_tasks[start_index:task_end]
        selected_tasks[group] = set(selected)

    for (model, bench), tasks in sorted(selected_tasks.items()):
        logging.info(
            "Selected tasks for %s/%s: %s",
            model,
            bench,
            ", ".join(sorted(tasks, key=natural_sort_key)),
        )

    return [
        path
        for path, group, task in eval_locations
        if task in selected_tasks[group] and is_evaluation_directory(path)
    ]


def configure_logging(log_dir: Path) -> Path:
    log_dir.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    log_path = log_dir / f"batch_pair_QA_{timestamp}.log"
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
        handlers=[
            logging.FileHandler(log_path, encoding="utf-8"),
            logging.StreamHandler(),
        ],
    )
    return log_path


def main(argv: Sequence[str] | None = None) -> int:
    use_project_root()
    args = parse_args(argv)
    results_root = project_path(args.results_root)
    log_path = configure_logging(project_path(args.log_dir))

    if args.max_retries < 1:
        logging.error("--max-retries must be at least 1.")
        return 1

    if args.tasks_per_bench is not None and args.tasks_per_bench < 1:
        logging.error("--tasks-per-bench must be at least 1.")
        return 1

    if args.task_start is not None and args.task_start < 1:
        logging.error("--task-start must be at least 1.")
        return 1

    if args.task_end is not None and args.task_end < 1:
        logging.error("--task-end must be at least 1.")
        return 1

    if (
        args.task_start is not None
        and args.task_end is not None
        and args.task_end < args.task_start
    ):
        logging.error("--task-end must be greater than or equal to --task-start.")
        return 1

    if args.tasks_per_bench is not None and (
        args.task_start is not None or args.task_end is not None
    ):
        logging.error(
            "--tasks-per-bench cannot be combined with --task-start or --task-end."
        )
        return 1

    if not results_root.is_dir():
        logging.error("Results root does not exist: %s", results_root)
        return 1

    if args.task_ids is not None:
        if any(task_id < 1 for task_id in args.task_ids):
            logging.error("--task-ids must be positive integers.")
            return 1
        if any(value is not None for value in (args.tasks_per_bench, args.task_start, args.task_end)):
            logging.error("--task-ids cannot be combined with count/position limits.")
            return 1

    eval_dirs = discover_evaluation_directories(
        results_root,
        tasks_per_bench=args.tasks_per_bench,
        task_start=args.task_start,
        task_end=args.task_end,
        benches=args.benches,
        task_ids=args.task_ids,
    )
    if not eval_dirs:
        logging.info(
            "No unprocessed evaluation directories with final_requirements.md found below: %s",
            results_root,
        )
        return 0

    logging.info("Log file: %s", log_path)
    logging.info("Model: %s | max retries per round: %d", args.model, args.max_retries)
    if args.benches is not None:
        logging.info("Selected benches: %s", ", ".join(args.benches))
    if args.task_ids is not None:
        logging.info("Numeric task IDs: %s", ", ".join(map(str, args.task_ids)))
    if args.tasks_per_bench is not None:
        logging.info("Task limit per model/bench: %d", args.tasks_per_bench)
    elif args.task_start is not None or args.task_end is not None:
        logging.info(
            "Task range per model/bench: %d-%s (1-based, inclusive)",
            args.task_start or 1,
            args.task_end if args.task_end is not None else "last",
        )
    logging.info("Discovered %d evaluation directories.", len(eval_dirs))
    for eval_dir in eval_dirs:
        logging.info("Discovered: %s", eval_dir)

    if args.dry_run:
        logging.info("Dry run complete; no evaluations were processed.")
        return 0

    pair_script = Path("evaluation/pair_QA_chat.py")
    if not pair_script.is_file():
        logging.error("Pair QA script does not exist: %s", pair_script)
        return 1

    failed: list[Path] = []
    for index, eval_dir in enumerate(eval_dirs, start=1):
        logging.info("[%d/%d] Starting: %s", index, len(eval_dirs), eval_dir)
        result = subprocess.run(
            [
                sys.executable,
                str(pair_script),
                str(eval_dir),
                "--source-model",
                eval_dir.parents[4].name,
                "--model",
                args.model,
                "--max-retries",
                str(args.max_retries),
            ],
            text=True,
            capture_output=True,
        )
        if result.stdout.strip():
            logging.info("[%d/%d] stdout:\n%s", index, len(eval_dirs), result.stdout.strip())
        if result.stderr.strip():
            logging.warning("[%d/%d] stderr:\n%s", index, len(eval_dirs), result.stderr.strip())

        if result.returncode == 0:
            logging.info("[%d/%d] Completed successfully.", index, len(eval_dirs))
        else:
            failed.append(eval_dir)
            logging.error("[%d/%d] Failed with exit code %d.", index, len(eval_dirs), result.returncode)

    logging.info(
        "Batch complete: %d succeeded, %d failed.", len(eval_dirs) - len(failed), len(failed)
    )
    for eval_dir in failed:
        logging.error("Failed directory: %s", eval_dir)
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
