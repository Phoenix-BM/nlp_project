#!/usr/bin/env python3
"""Build the result tables from results.

    python analysis/make_tables.py            # prints the main table, writes results/*

Inputs are the compact tables written by collect_runs.py, so this script needs
no raw runs and no API access.
"""

from __future__ import annotations

import argparse
import collections
import json
import re
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

from common import (CONDITION_NAMES, CONDITIONS, MODEL_NAMES, MODELS, PERSONAS,
                    bootstrap_ci, load_labels, load_runs)


def fmt(x, digits=3):
    return "--" if x is None or (isinstance(x, float) and np.isnan(x)) else f"{x:.{digits}f}"


# --------------------------------------------------------------------------- tables
def main_table(d: pd.DataFrame) -> pd.DataFrame:
    """Per model and condition: document quality, dialogue process, cost."""
    rows = []
    for model in MODELS:
        for condition in CONDITIONS:
            s = d[(d.model == model) & (d.condition == condition)]
            row = {
                "model": model, "condition": condition, "n": len(s),
                "coverage": s.coverage.mean(), "contradiction": s.contradiction.mean(),
                "net_alignment": s.net_alignment.mean(), "doc_words": s.doc_words.mean(),
                "assistant_tokens": s.assistant_tokens.mean(), "simulator_tokens": s.simulator_tokens.mean(),
                "total_tokens": s.total_tokens.mean(), "assistant_calls": s.assistant_calls.mean(),
                "simulator_calls": s.simulator_calls.mean(),
            }
            if condition != "direct":
                row.update(
                    rounds=s.rounds.mean(), questions=s.n_questions.mean(), eqr=s.eqr.mean(),
                    items_per_question=s.items_per_question.mean(), clarified_share=s.clarified_share.mean(),
                    retention=s.retention.mean(), n_process=int(s.n_questions.gt(0).sum()),
                )
            rows.append(row)
    return pd.DataFrame(rows)


def paired_table(d: pd.DataFrame) -> pd.DataFrame:
    """Paired difference to the direct baseline over the same tasks."""
    rows = []
    for model in MODELS:
        m = d[d.model == model]
        cov = m.pivot(index="task", columns="condition", values="coverage")
        con = m.pivot(index="task", columns="condition", values="contradiction")
        for persona in PERSONAS:
            diff = (cov[persona] - cov["direct"]).to_numpy()
            lo, hi = bootstrap_ci(diff)
            dcon = (con[persona] - con["direct"]).to_numpy()
            clo, chi = bootstrap_ci(dcon)
            rows.append({
                "model": model, "condition": persona, "n": len(diff),
                "d_coverage": diff.mean(), "ci_lo": lo, "ci_hi": hi, "sd": diff.std(ddof=1),
                "wins": float(np.mean(diff > 0)), "losses": float(np.mean(diff < 0)),
                "min": diff.min(), "max": diff.max(),
                "wilcoxon_p": stats.wilcoxon(diff).pvalue,
                "d_contradiction": dcon.mean(), "dcon_lo": clo, "dcon_hi": chi,
                "relative_gain": cov[persona].mean() / cov["direct"].mean(),
            })
    return pd.DataFrame(rows)


def transition_table(labels: dict, tasks: list) -> pd.DataFrame:
    """How each checklist item moves between the direct and the clarified document."""
    rows = []
    for model in MODELS:
        for persona in PERSONAS:
            shares = collections.defaultdict(list)
            for task in tasks:
                a, b = labels[(model, task, "direct")]["labels"], labels[(model, task, persona)]["labels"]
                counts = collections.Counter(x + y for x, y in zip(a, b))
                for key in ("mc", "vc", "cc", "cm", "cv", "mv", "vm", "vv", "mm"):
                    shares[key].append(counts.get(key, 0) / len(a))
            s = {k: float(np.mean(v)) for k, v in shares.items()}
            rows.append({
                "model": model, "condition": persona,
                "gained": s["mc"] + s["vc"], "kept": s["cc"], "lost": s["cm"] + s["cv"],
                "contradiction_fixed": s["vc"] + s["vm"], "contradiction_new": s["mv"] + s["cv"],
                "never_covered": s["mm"] + s["mv"] + s["vm"] + s["vv"],
            })
    return pd.DataFrame(rows)


def atomic_positions(task_dir: Path):
    """Map each atomic id to (flat index, top-level section of the reference document)."""
    norm = lambda s: re.sub(r"\s+", " ", s).strip()
    sections, name, buffer = [], None, []
    for line in (task_dir / "requirements.md").read_text(encoding="utf-8").splitlines():
        if line.startswith("# "):
            if name is not None:
                sections.append((name, norm(" ".join(buffer))))
            name, buffer = line[2:].strip(), []
        else:
            buffer.append(line)
    sections.append((name, norm(" ".join(buffer))))

    index, section_of, previous, k = {}, [], "Overview", 0
    for i, entry in enumerate(json.loads((task_dir / "atomic.json").read_text(encoding="utf-8")), 1):
        parent = norm(entry["requirement"])
        stripped = norm(re.sub(r"^[-*\d.\s]+", "", parent))
        found = next((n for n, text in sections if parent[:60] in text or stripped[:50] in text), previous)
        previous = found
        for j, _ in enumerate(entry["atomic"], 1):
            index[f"R{i}.A{j}"] = k
            section_of.append(found)
            k += 1
    return index, section_of


def section_and_source_tables(labels: dict, tasks: list, data_root: Path):
    """Coverage by section of the reference, and where covered items come from."""
    by_section = collections.defaultdict(lambda: collections.defaultdict(list))
    source = collections.defaultdict(lambda: collections.defaultdict(list))
    section_sizes = collections.Counter()
    for task in tasks:
        index, section_of = atomic_positions(data_root / "gamecraft-bench" / task)
        section_sizes.update(section_of)
        n = len(section_of)
        for model in MODELS:
            direct = labels[(model, task, "direct")]["labels"]
            for condition in CONDITIONS:
                row = labels[(model, task, condition)]
                lab = row["labels"]
                for section in sorted(set(section_of)):
                    idx = [i for i, s in enumerate(section_of) if s == section]
                    by_section[(model, condition)][section].append(sum(lab[i] == "c" for i in idx) / len(idx))
                if condition == "direct":
                    continue
                clarified = {index[a] for a in row["clarified"] if a in index}
                src = source[(model, condition)]
                src["clarified_written"].append(sum(lab[i] == "c" for i in clarified) / n)
                src["clarified_lost"].append(sum(lab[i] != "c" for i in clarified) / n)
                other = [i for i in range(n) if i not in clarified]
                src["unattributed_kept"].append(sum(lab[i] == "c" and direct[i] == "c" for i in other) / n)
                src["unattributed_new"].append(sum(lab[i] == "c" and direct[i] != "c" for i in other) / n)
                src["contradicted"].append(sum(lab[i] == "v" for i in other) / n)
                src["missing"].append(sum(lab[i] == "m" for i in other) / n)

    section_rows = [
        {"model": m, "condition": c, **{s: float(np.mean(v)) for s, v in sec.items()}}
        for (m, c), sec in by_section.items()
    ]
    source_rows = [
        {"model": m, "condition": c, **{k: float(np.mean(v)) for k, v in src.items()}}
        for (m, c), src in source.items()
    ]
    total = sum(section_sizes.values())
    sizes = {s: section_sizes[s] / total for s in section_sizes}
    return pd.DataFrame(section_rows), pd.DataFrame(source_rows), sizes


def round_table(d: pd.DataFrame, q: pd.DataFrame) -> pd.DataFrame:
    """Per round: how many dialogues are still running and how productive the questions are."""
    rows = []
    for model in MODELS:
        for persona in PERSONAS:
            runs = d[(d.model == model) & (d.condition == persona)]
            qs = q[(q.model == model) & (q.condition == persona)]
            for r in range(1, int(runs.rounds.max()) + 1):
                at = qs[qs["round"] == r]
                per_task = at.groupby("task").effective.mean()
                rows.append({
                    "model": model, "condition": persona, "round": r,
                    "active_share": float((runs.rounds >= r).mean()), "active_dialogues": int((runs.rounds >= r).sum()),
                    "questions_per_dialogue": len(at) / max(at.task.nunique(), 1),
                    "eqr": float(per_task.mean()) if len(per_task) else np.nan,
                })
    return pd.DataFrame(rows)


def last_round_table(d: pd.DataFrame, q: pd.DataFrame) -> pd.DataFrame:
    """Compare the yield of the first and the last round of each dialogue."""
    q = q.merge(d[["model", "task", "condition", "rounds"]], on=["model", "task", "condition"])
    rows = []
    for model in MODELS:
        for persona in PERSONAS:
            s = q[(q.model == model) & (q.condition == persona) & (q.rounds >= 2)]
            first = s[s["round"] == 1].groupby("task").effective.mean()
            last = s[s["round"] == s["rounds"]].groupby("task").effective.mean()
            both = pd.concat([first.rename("first"), last.rename("last")], axis=1).dropna()
            rows.append({"model": model, "condition": persona, "n": len(both),
                         "eqr_first_round": both["first"].mean(), "eqr_last_round": both["last"].mean()})
    return pd.DataFrame(rows)


def dataset_stats(d: pd.DataFrame, data_root: Path) -> dict:
    tasks_dir = data_root / "gamecraft-bench"
    words = lambda p: len(p.read_text(encoding="utf-8").split())
    reference = [words(t / "requirements.md") for t in sorted(tasks_dir.iterdir()) if t.is_dir()]
    intent = [words(t / "intent.md") for t in sorted(tasks_dir.iterdir()) if t.is_dir()]
    items = d.drop_duplicates("task").n_reference_items
    return {
        "tasks": len(reference), "genres": int(d.genre.nunique()),
        "reference_words_mean": float(np.mean(reference)), "reference_words_min": int(min(reference)),
        "reference_words_max": int(max(reference)), "intent_words_mean": float(np.mean(intent)),
        "items_mean": float(items.mean()), "items_median": float(items.median()),
        "items_min": int(items.min()), "items_max": int(items.max()), "items_total": int(items.sum()),
    }


# --------------------------------------------------------------------------- LaTeX
def latex_main(main: pd.DataFrame, paired: pd.DataFrame) -> str:
    lines = [
        r"\begin{tabular}{@{}llcccccccc@{}}", r"\toprule",
        r" & & \multicolumn{3}{c}{Document} & \multicolumn{3}{c}{Dialogue} & \multicolumn{2}{c}{Tokens}\\",
        r"\cmidrule(lr){3-5}\cmidrule(lr){6-8}\cmidrule(l){9-10}",
        r"Model & User & Cov.\,$\uparrow$ & $\Delta$Cov. & Contra.\,$\downarrow$ & Rounds & EQR & Kept & Model & +User\\",
        r"\midrule",
    ]
    for model in MODELS:
        for condition in CONDITIONS:
            r = main[(main.model == model) & (main.condition == condition)].iloc[0]
            name = MODEL_NAMES[model] if condition == "direct" else ""
            if condition == "direct":
                delta, rounds, eqr, kept = "--", "--", "--", "--"
            else:
                p = paired[(paired.model == model) & (paired.condition == condition)].iloc[0]
                delta = f"$+${p.d_coverage:.3f}"
                rounds, eqr, kept = f"{r.rounds:.1f}", f"{r.eqr:.2f}", f"{r.retention:.2f}"
            cov = f"{r.coverage:.3f}"
            if condition == "expert":
                cov = r"\textbf{" + cov + "}"
            lines.append(
                f"{name} & {CONDITION_NAMES[condition]} & {cov} & {delta} & {100 * r.contradiction:.1f}\\% & "
                f"{rounds} & {eqr} & {kept} & {r.assistant_tokens / 1000:.1f} & {r.total_tokens / 1000:.1f}\\\\"
            )
        if model != MODELS[-1]:
            lines.append(r"\addlinespace")
    lines += [r"\bottomrule", r"\end{tabular}"]
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--summary", type=Path, default=Path("results"))
    parser.add_argument("--data-root", type=Path, default=Path("data"))
    parser.add_argument("--out", type=Path, default=Path("results"))
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)

    d = load_runs(args.summary)
    q = pd.read_csv(args.summary / "questions.csv")
    labels = load_labels(args.summary)
    tasks = sorted(d.task.unique())

    main_t, paired_t = main_table(d), paired_table(d)
    transitions = transition_table(labels, tasks)
    sections, sources, section_sizes = section_and_source_tables(labels, tasks, args.data_root)
    rounds_t, last_t = round_table(d, q), last_round_table(d, q)
    genre = (d.groupby(["genre", "model", "condition"]).coverage.mean().unstack("condition")[CONDITIONS]
             .reset_index())
    genre_sizes = d.drop_duplicates("task").genre.value_counts().to_dict()

    for name, table in [("main", main_t), ("paired", paired_t), ("transitions", transitions),
                        ("sections", sections), ("sources", sources), ("rounds", rounds_t),
                        ("first_vs_last_round", last_t), ("genre", genre)]:
        table.to_csv(args.out / f"{name}.csv", index=False, float_format="%.4f")
    (args.out / "main_table.tex").write_text(latex_main(main_t, paired_t), encoding="utf-8")

    interactive = d[d.condition != "direct"]
    headline = {
        "dataset": dataset_stats(d, args.data_root),
        "section_share_of_items": section_sizes,
        "genre_sizes": genre_sizes,
        "runs": int(len(d)),
        "interactive_runs_with_zero_rounds": int((interactive.rounds == 0).sum()),
        "interactive_runs_without_question_labels": int(((interactive.rounds > 0) & interactive.n_questions.isna()).sum()),
        "runs_hitting_round_cap": int(d.forced_summary.sum()),
        "max_rounds_observed": int(d.rounds.max()),
        "coverage": {m: {c: float(main_t[(main_t.model == m) & (main_t.condition == c)].coverage.iloc[0])
                         for c in CONDITIONS} for m in MODELS},
        "contradiction": {m: {c: float(main_t[(main_t.model == m) & (main_t.condition == c)].contradiction.iloc[0])
                              for c in CONDITIONS} for m in MODELS},
        "pooled_over_models": {
            c: {"coverage": float(d[d.condition == c].coverage.mean()),
                "contradiction": float(d[d.condition == c].contradiction.mean()),
                "doc_words": float(d[d.condition == c].doc_words.mean())}
            for c in CONDITIONS
        },
        "token_totals": {
            "assistant": int(d.assistant_tokens.sum()), "simulator": int(d.simulator_tokens.sum()),
            "assistant_calls": int(d.assistant_calls.sum()), "simulator_calls": int(d.simulator_calls.sum()),
        },
    }
    (args.out / "headline.json").write_text(json.dumps(headline, indent=2) + "\n", encoding="utf-8")

    # Console view of the main table.
    print(f"{'model':<17}{'user':<13}{'cov':>6}{'d_cov':>8}{'contra':>8}{'rounds':>8}{'EQR':>6}"
          f"{'items/q':>9}{'kept':>6}{'model k':>9}{'total k':>9}")
    for _, r in main_t.iterrows():
        if r.condition == "direct":
            delta = ""
        else:
            p = paired_t[(paired_t.model == r.model) & (paired_t.condition == r.condition)].iloc[0]
            delta = f"+{p.d_coverage:.3f}"
        print(f"{MODEL_NAMES[r.model]:<17}{CONDITION_NAMES[r.condition]:<13}{r.coverage:>6.3f}{delta:>8}"
              f"{100 * r.contradiction:>7.1f}%{fmt(r.get('rounds'), 1):>8}{fmt(r.get('eqr'), 2):>6}"
              f"{fmt(r.get('items_per_question'), 2):>9}{fmt(r.get('retention'), 2):>6}"
              f"{r.assistant_tokens / 1000:>9.1f}{r.total_tokens / 1000:>9.1f}")
    print(f"\nwrote {args.out}/")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
