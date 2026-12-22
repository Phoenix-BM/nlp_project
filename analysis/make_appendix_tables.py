#!/usr/bin/env python3
"""Write the LaTeX tables of the appendix from results.

    python analysis/make_appendix_tables.py      # after make_tables.py
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import pandas as pd

from common import CONDITION_NAMES, CONDITIONS, MODEL_NAMES, MODELS, PERSONAS, load_runs


def write(path: Path, lines: list) -> None:
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("wrote", path)


def first_in_group(model: str, condition: str, first: str) -> str:
    return MODEL_NAMES[model] if condition == first else ""


def signed(value: float, digits: int) -> str:
    """Number with an explicit sign, set as a mathematical plus or minus."""
    return f"${'-' if value < 0 else '+'}${abs(value):.{digits}f}"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--summary", type=Path, default=Path("results"))
    parser.add_argument("--tables", type=Path, default=Path("results"))
    args = parser.parse_args()
    t = args.tables
    d = load_runs(args.summary)

    # Paired statistics.
    paired = pd.read_csv(t / "paired.csv")
    main = pd.read_csv(t / "main.csv")
    lines = [r"\begin{tabular}{@{}llccccccc@{}}", r"\toprule",
             r"Model & User & $\Delta$Cov. & SD & Better & Worse & Min & Max & $\Delta$Contra.\\", r"\midrule"]
    for model in MODELS:
        for persona in PERSONAS:
            r = paired[(paired.model == model) & (paired.condition == persona)].iloc[0]
            lines.append(
                f"{first_in_group(model, persona, 'expert')} & {CONDITION_NAMES[persona]} & {signed(r.d_coverage, 3)} & {r.sd:.3f} & "
                f"{100 * r.wins:.0f}\\% & {100 * r.losses:.0f}\\% & {signed(r['min'], 2)} & {signed(r['max'], 2)} & "
                f"{signed(100 * r.d_contradiction, 2)}\\\\")
        if model != MODELS[-1]:
            lines.append(r"\addlinespace")
    lines += [r"\bottomrule", r"\end{tabular}"]
    write(t / "paired_table.tex", lines)

    # Process metrics.
    lines = [r"\begin{tabular}{@{}llcccccc@{}}", r"\toprule",
             r"Model & User & Rounds & Questions & EQR & Items per question & Settled share & Kept\\", r"\midrule"]
    for model in MODELS:
        for persona in PERSONAS:
            r = main[(main.model == model) & (main.condition == persona)].iloc[0]
            lines.append(
                f"{first_in_group(model, persona, 'expert')} & {CONDITION_NAMES[persona]} & {r.rounds:.2f} & {r.questions:.1f} & "
                f"{r.eqr:.3f} & {r.items_per_question:.2f} & {r.clarified_share:.3f} & {r.retention:.3f}\\\\")
        if model != MODELS[-1]:
            lines.append(r"\addlinespace")
    lines += [r"\bottomrule", r"\end{tabular}"]
    write(t / "process_table.tex", lines)

    # Item transitions and coverage by section.
    trans = pd.read_csv(t / "transitions.csv")
    sections = pd.read_csv(t / "sections.csv")
    lines = [r"\begin{tabular}{@{}llccccccc@{}}", r"\toprule",
             r" & & \multicolumn{4}{c}{Checklist items, direct $\rightarrow$ clarified} & \multicolumn{3}{c}{Coverage by section}\\",
             r"\cmidrule(lr){3-6}\cmidrule(l){7-9}",
             r"Model & User & Gained & Kept & Lost & Never & Overview & Functional & Acceptance\\", r"\midrule"]
    for model in MODELS:
        for condition in CONDITIONS:
            s = sections[(sections.model == model) & (sections.condition == condition)].iloc[0]
            if condition == "direct":
                moves = "-- & -- & -- & --"
            else:
                r = trans[(trans.model == model) & (trans.condition == condition)].iloc[0]
                moves = f"{r.gained:.3f} & {r.kept:.3f} & {r.lost:.3f} & {r.never_covered:.3f}"
            lines.append(
                f"{first_in_group(model, condition, 'direct')} & {CONDITION_NAMES[condition]} & {moves} & "
                f"{s['Overview']:.2f} & {s['Functional Requirements']:.2f} & {s['Acceptance Criteria']:.2f}\\\\")
        if model != MODELS[-1]:
            lines.append(r"\addlinespace")
    lines += [r"\bottomrule", r"\end{tabular}"]
    write(t / "transitions_table.tex", lines)

    # Coverage by genre, pooled over the three models.
    headline = json.loads((t / "headline.json").read_text(encoding="utf-8"))
    genre = d.groupby(["genre", "condition"]).coverage.mean().unstack("condition")[CONDITIONS]
    genre["n"] = pd.Series(headline["genre_sizes"])
    genre = genre.sort_values("expert", ascending=False)
    lines = [r"\begin{tabular}{@{}lccccc@{}}", r"\toprule",
             r"Genre & Tasks & Direct & Expert & Vague & Mind changer\\", r"\midrule"]
    for name, r in genre.iterrows():
        lines.append(f"{name} & {int(r.n)} & {r.direct:.2f} & {r.expert:.2f} & {r.vague:.2f} & {r.changer:.2f}\\\\")
    lines += [r"\bottomrule", r"\end{tabular}"]
    write(t / "genre_table.tex", lines)

    # Run setup and cost per model.
    lines = [r"\begin{tabular}{@{}llccc@{}}", r"\toprule",
             r"Model & API model ID & Runs & Model tokens & User tokens\\", r"\midrule"]
    for model in MODELS:
        s = d[d.model == model]
        ids = ", ".join(sorted(s.assistant_model.unique()))
        lines.append(f"{MODEL_NAMES[model]} & \\texttt{{{ids}}} & {len(s)} & "
                     f"{s.assistant_tokens.sum() / 1e6:.1f}M & {s.simulator_tokens.sum() / 1e6:.1f}M\\\\")
    lines += [r"\bottomrule", r"\end{tabular}"]
    write(t / "setup_table.tex", lines)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
