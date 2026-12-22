"""Shared loading code and display names for the analysis scripts."""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

MODELS = ["glm-5.3", "deepseek-v4-pro", "qwen3-235b-a22b"]
MODEL_NAMES = {"glm-5.3": "GLM-5.3", "deepseek-v4-pro": "DeepSeek-V4-Pro", "qwen3-235b-a22b": "Qwen3-235B-A22B"}
CONDITIONS = ["direct", "expert", "vague", "changer"]
PERSONAS = ["expert", "vague", "changer"]
CONDITION_NAMES = {"direct": "Direct", "expert": "Expert", "vague": "Vague", "changer": "Mind changer"}


def load_runs(summary_dir: Path) -> pd.DataFrame:
    """Read runs.csv and add the derived per-run metrics used in the report."""
    d = pd.read_csv(Path(summary_dir) / "runs.csv")
    d["coverage"] = d.n_covered / d.n_items
    d["contradiction"] = d.n_violated / d.n_items
    d["omission"] = d.n_missing / d.n_items
    d["net_alignment"] = d.coverage - d.contradiction
    # Process metrics are undefined for runs that asked no question.
    asked = d.n_questions > 0
    d["eqr"] = np.where(asked, d.n_effective / d.n_questions.where(asked), np.nan)
    d["items_per_question"] = np.where(asked, d.unique_clarified / d.n_questions.where(asked), np.nan)
    d["clarified_share"] = d.unique_clarified / d.n_items
    has_clarified = d.unique_clarified > 0
    d["retention"] = np.where(has_clarified, d.clarified_covered / d.unique_clarified.where(has_clarified), np.nan)
    d["assistant_tokens"] = d.assistant_prompt_tokens + d.assistant_completion_tokens
    d["simulator_tokens"] = d.simulator_prompt_tokens + d.simulator_completion_tokens
    d["total_tokens"] = d.assistant_tokens + d.simulator_tokens
    return d


def load_labels(summary_dir: Path) -> dict:
    """Return {(model, task, condition): {"labels": str, "clarified": [atomic ids]}}."""
    labels = {}
    with (Path(summary_dir) / "labels.jsonl").open(encoding="utf-8") as handle:
        for line in handle:
            row = json.loads(line)
            labels[(row["model"], row["task"], row["condition"])] = row
    return labels


def bootstrap_ci(values, n_boot: int = 10000, seed: int = 0, level: float = 0.95):
    """Percentile bootstrap interval for the mean, resampling tasks."""
    values = np.asarray(values, dtype=float)
    values = values[~np.isnan(values)]
    rng = np.random.default_rng(seed)
    means = rng.choice(values, size=(n_boot, len(values)), replace=True).mean(axis=1)
    lo, hi = np.percentile(means, [100 * (1 - level) / 2, 100 * (1 + level) / 2])
    return float(lo), float(hi)
