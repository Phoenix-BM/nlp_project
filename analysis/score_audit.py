#!/usr/bin/env python3
"""Agreement between the automatic judge and a blinded second rater.

    python analysis/score_audit.py --key results/key.csv --rater results/rater_labels.csv

The audit sample is stratified by judge label (see make_audit_sample.py), so the
script reports agreement within each judge label and Cohen's kappa on the sample.
It also re-weights the per-label agreement by how often the judge uses each label
in the full study, which estimates agreement on a random item.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import pandas as pd

LABELS = ["fully_covered", "missing", "violated"]


def cohen_kappa(a: pd.Series, b: pd.Series) -> float:
    observed = float((a == b).mean())
    expected = sum(float((a == label).mean()) * float((b == label).mean()) for label in LABELS)
    return (observed - expected) / (1 - expected)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--key", type=Path, default=Path("results/key.csv"))
    parser.add_argument("--rater", type=Path, default=Path("results/rater_labels.csv"))
    parser.add_argument("--summary", type=Path, default=Path("results"))
    parser.add_argument("--out", type=Path, default=Path("results/agreement.json"))
    args = parser.parse_args()

    key = pd.read_csv(args.key)
    rater = pd.read_csv(args.rater)[["audit_id", "rater_label", "rater_note"]]
    merged = key.merge(rater, on="audit_id", how="inner", validate="one_to_one")
    assert len(merged) == len(key), "every audited item needs a rater label"
    assert set(merged.rater_label) <= set(LABELS), "unexpected rater label"
    merged["agree"] = merged.judge_label == merged.rater_label
    merged["borderline"] = merged.rater_note.fillna("").str.upper().str.startswith("BORDERLINE")

    confusion = pd.crosstab(merged.judge_label, merged.rater_label).reindex(index=LABELS, columns=LABELS, fill_value=0)
    per_label = merged.groupby("judge_label").agree.mean().reindex(LABELS)

    # Label frequencies of the judge over the full study, for the weighted estimate.
    runs = pd.read_csv(args.summary / "runs.csv")
    totals = {"fully_covered": runs.n_covered.sum(), "missing": runs.n_missing.sum(), "violated": runs.n_violated.sum()}
    weights = {k: v / sum(totals.values()) for k, v in totals.items()}
    weighted = float(sum(per_label[label] * weights[label] for label in LABELS))

    report = {
        "items": int(len(merged)), "documents": int(merged.audit_id.str.split("-").str[0].nunique()),
        "raw_agreement": float(merged.agree.mean()), "cohen_kappa": cohen_kappa(merged.judge_label, merged.rater_label),
        "agreement_by_judge_label": {k: float(v) for k, v in per_label.items()},
        "judge_label_share_in_study": {k: float(v) for k, v in weights.items()},
        "agreement_weighted_to_study": weighted,
        "agreement_excluding_borderline": float(merged[~merged.borderline].agree.mean()),
        "borderline_items": int(merged.borderline.sum()),
        "confusion_judge_rows_rater_columns": confusion.to_dict(orient="index"),
        "agreement_by_condition": {k: float(v) for k, v in merged.groupby("condition").agree.mean().items()},
        "agreement_by_model": {k: float(v) for k, v in merged.groupby("model").agree.mean().items()},
    }
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    merged.to_csv(args.out.with_name("audit_merged.csv"), index=False)

    print(confusion.to_string())
    print(f"\nitems {len(merged)}  raw agreement {report['raw_agreement']:.3f}  kappa {report['cohen_kappa']:.3f}  "
          f"weighted to study {weighted:.3f}")
    print("by judge label:", {k: round(v, 3) for k, v in report["agreement_by_judge_label"].items()})
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
