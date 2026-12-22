#!/usr/bin/env python3
"""Draw the figures of the report from results.

    python analysis/make_figures.py                 # report figures (PDF + PNG)
    python analysis/make_figures.py --poster        # larger type for the poster

Colour identifies the model in every figure. Conditions are encoded by position,
marker shape or panel, and the direct baseline is always grey.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.lines import Line2D

from common import CONDITION_NAMES, MODEL_NAMES, MODELS, PERSONAS, load_runs

# Categorical slots 1 to 3 of the palette (validated for colour-vision deficiency on white).
MODEL_COLOR = {"glm-5.3": "#2a78d6", "deepseek-v4-pro": "#eb6834", "qwen3-235b-a22b": "#1baf7a"}
INK, INK2, MUTED, GRID, AXIS, BASELINE_GREY = "#0b0b0b", "#52514e", "#898781", "#e1e0d9", "#c3c2b7", "#898781"
PERSONA_MARKER = {"expert": "o", "vague": "^", "changer": "s"}
# The poster uses the same geometry with larger type and taller panels.
FONT_BOOST = 1.0
HEIGHT_BOOST = 1.0
# Rows are one unit apart. The gap between two model groups holds the header line of the lower group.
GROUP_GAP = 1.35
# Panel titles of the main figure: centred over their panel and set clear of the first header line.
TITLE = {"loc": "center", "pad": 9}


def style(scale: float) -> None:
    scale = scale * FONT_BOOST
    plt.rcParams.update({
        "font.family": "sans-serif",
        # Arial comes with separate bold and italic files. Helvetica Neue is a font collection of which
        # matplotlib reads the regular face only, so bold and italic text would silently stay regular.
        "font.sans-serif": ["Arial", "Helvetica Neue", "Helvetica", "DejaVu Sans"],
        "font.size": 7.5 * scale, "axes.titlesize": 8 * scale, "axes.labelsize": 7.5 * scale,
        "xtick.labelsize": 7 * scale, "ytick.labelsize": 7.5 * scale, "legend.fontsize": 7 * scale,
        "axes.edgecolor": AXIS, "axes.linewidth": 0.6, "axes.labelcolor": INK2, "text.color": INK,
        "xtick.color": MUTED, "ytick.color": MUTED, "xtick.major.width": 0.6, "ytick.major.width": 0.6,
        "xtick.major.size": 2.5, "ytick.major.size": 0, "axes.spines.top": False, "axes.spines.right": False,
        "axes.grid": False, "grid.color": GRID, "grid.linewidth": 0.6, "grid.linestyle": "-",
        "legend.frameon": False, "pdf.fonttype": 42, "ps.fonttype": 42, "savefig.dpi": 600,
        "figure.dpi": 150, "axes.titleweight": "bold", "axes.titlelocation": "left",
    })


def save(fig, out: Path, name: str) -> None:
    out.mkdir(parents=True, exist_ok=True)
    fig.savefig(out / f"{name}.pdf", bbox_inches="tight", pad_inches=0.02)
    fig.savefig(out / f"{name}.png", bbox_inches="tight", pad_inches=0.02)
    plt.close(fig)
    print("wrote", out / f"{name}.pdf")


def row_positions():
    """Nine rows (model x user type) with a gap between models. Returns {(model, persona): y}."""
    y, pos = 0.0, {}
    for model in MODELS:
        for persona in PERSONAS:
            pos[(model, persona)] = y
            y += 1.0
        y += GROUP_GAP
    return pos


# --------------------------------------------------------------------------- figure: main comparison
def figure_main(d: pd.DataFrame, out: Path, scale: float, name: str = "fig_main") -> None:
    pos = row_positions()
    fig, axes = plt.subplots(
        1, 3, figsize=(5.75 * scale, 2.6 * scale * HEIGHT_BOOST), sharey=True,
        gridspec_kw={"width_ratios": [1.0, 0.82, 1.2], "wspace": 0.12},
    )
    ax_cov, ax_con, ax_delta = axes
    rng = np.random.default_rng(1)
    ms = 5.2 * scale
    left_edge = -0.52 - 0.34 * (FONT_BOOST - 1)  # room for the "% worse" labels
    baseline_labels = []

    for model in MODELS:
        m = d[d.model == model]
        color = MODEL_COLOR[model]
        cov = m.pivot(index="task", columns="condition", values="coverage")
        con = m.pivot(index="task", columns="condition", values="contradiction") * 100
        ys = [pos[(model, p)] for p in PERSONAS]
        top, bottom = min(ys) - 0.42, max(ys) + 0.42
        header_y = top - 0.2  # text baseline of the group header, just above the baseline tick

        for ax, table, digits, unit in ((ax_cov, cov, 2, ""), (ax_con, con, 1, "%")):
            base = table["direct"].mean()
            ax.plot([base, base], [top, bottom], color=BASELINE_GREY, lw=1.1 * scale, solid_capstyle="butt", zorder=2)
            for persona in PERSONAS:
                y, value = pos[(model, persona)], table[persona].mean()
                ax.plot([base, value], [y, y], color=color, lw=1.6 * scale, alpha=0.45, solid_capstyle="butt", zorder=2)
                ax.plot(value, y, "o", ms=ms, color=color, mec="white", mew=0.9 * scale, zorder=3)
                # Value labels sit clear of the connector: right of the dot in (a), right of the baseline in (b).
                x_text = value + 0.022 if ax is ax_cov else base + 0.16
                ax.text(x_text, y, f"{value:.{digits}f}", va="center", ha="left", color=INK, fontsize=7 * scale * FONT_BOOST)
            baseline_labels.append((ax, ax.text(base, header_y, f"direct {base:.{digits}f}{unit}", va="baseline",
                                                ha="center", color=INK2, fontsize=6.6 * scale * FONT_BOOST)))

        for persona in PERSONAS:
            y = pos[(model, persona)]
            diff = (cov[persona] - cov["direct"]).to_numpy()
            jitter = rng.uniform(-0.27, 0.27, len(diff))
            ax_delta.scatter(diff, y + jitter, s=3.2 * scale**2, color=color, alpha=0.42, linewidths=0, zorder=2)
            ax_delta.plot([diff.mean()] * 2, [y - 0.36, y + 0.36], color=INK, lw=1.3 * scale, zorder=4)
            worse = np.mean(diff < 0)
            if worse > 0:
                ax_delta.text(left_edge + 0.02, y, f"{100 * worse:.0f}% worse", va="center", ha="left", color=INK2,
                              fontsize=6.4 * scale * FONT_BOOST)

        # The full model name heads its group on one line, flush right with the user-type labels below it.
        ax_cov.annotate(MODEL_NAMES[model], xy=(0, header_y), xycoords=ax_cov.get_yaxis_transform(),
                        xytext=(-plt.rcParams["ytick.major.pad"], 0), textcoords="offset points",
                        va="baseline", ha="right", color=INK, fontsize=7.5 * scale * FONT_BOOST, fontweight="bold",
                        fontstyle="italic", annotation_clip=False)

    yticks = [pos[k] for k in pos]
    ax_cov.set_yticks(yticks)
    ax_cov.set_yticklabels([CONDITION_NAMES[p] for (_, p) in pos], color=INK2)
    ax_cov.set_ylim(max(yticks) + 0.75, min(yticks) - 1.3)

    ax_cov.set_xlim(0, 0.72)
    ax_cov.set_xticks([0, 0.2, 0.4, 0.6])
    ax_cov.set_title("(a) Coverage", **TITLE)
    ax_cov.set_xlabel("share of items covered")
    ax_con.set_xlim(0, 4.6)
    ax_con.set_xticks([0, 1, 2, 3, 4])
    ax_con.set_title("(b) Contradictions", **TITLE)
    ax_con.set_xlabel("% contradicted")
    ax_delta.set_xlim(left_edge, 0.78)
    ax_delta.set_xticks([-0.2, 0, 0.2, 0.4, 0.6])
    ax_delta.axvline(0, color=BASELINE_GREY, lw=1.1 * scale, zorder=1)
    ax_delta.set_title("(c) Change per task", **TITLE)
    ax_delta.set_xlabel("coverage change against direct")
    for ax in axes:
        ax.xaxis.grid(True)
        ax.set_axisbelow(True)
        ax.spines["left"].set_visible(False)
        ax.tick_params(axis="y", length=0)

    # A baseline label sits centred above its tick. Near the left edge it would run out of the panel and into
    # the model name, so there it starts at the tick instead.
    renderer = fig.canvas.get_renderer()
    for ax, label in baseline_labels:
        if label.get_window_extent(renderer).x0 < ax.get_window_extent(renderer).x0:
            label.set_ha("left")

    handles = [
        Line2D([0], [0], color=BASELINE_GREY, lw=1.1 * scale, label="direct drafting"),
        Line2D([0], [0], marker="o", color="none", mfc=INK2, mec="white", ms=ms, label="after clarification"),
        Line2D([0], [0], marker="|", color=INK, lw=0, ms=7 * scale, mew=1.3 * scale, label="mean change over 140 tasks"),
    ]
    fig.legend(handles=handles, loc="lower center", ncol=3, bbox_to_anchor=(0.5, -0.125), handletextpad=0.5, columnspacing=2.4)
    save(fig, out, name)


# --------------------------------------------------------------------------- figure: cost against coverage
def figure_cost(d: pd.DataFrame, out: Path, scale: float, name: str = "fig_cost") -> None:
    fig, ax = plt.subplots(figsize=(2.3 * scale, 1.95 * scale * HEIGHT_BOOST))
    g = d.groupby(["model", "condition"]).agg(tokens=("assistant_tokens", "mean"), coverage=("coverage", "mean"))
    # (dx, dy, horizontal alignment) of the model name relative to its expert point.
    label_offset = {"glm-5.3": (-0.2, 0.062, "right"), "deepseek-v4-pro": (-0.9, 0.0, "right"),
                    "qwen3-235b-a22b": (0.9, -0.028, "left")}
    for model in MODELS:
        color = MODEL_COLOR[model]
        x0, y0 = g.loc[(model, "direct"), "tokens"] / 1000, g.loc[(model, "direct"), "coverage"]
        for persona in PERSONAS:
            x, y = g.loc[(model, persona), "tokens"] / 1000, g.loc[(model, persona), "coverage"]
            ax.plot([x0, x], [y0, y], color=color, lw=1.0 * scale, alpha=0.5, zorder=2)
            ax.plot(x, y, PERSONA_MARKER[persona], ms=5.6 * scale, color=color, mec="white", mew=0.9 * scale, zorder=3)
        ax.plot(x0, y0, "o", ms=5.4 * scale, mfc="white", mec=color, mew=1.3 * scale, zorder=3)
        xe, ye = g.loc[(model, "expert"), "tokens"] / 1000, g.loc[(model, "expert"), "coverage"]
        dx, dy, align = label_offset[model]
        ax.text(xe + dx, ye + dy, MODEL_NAMES[model].split("-")[0], color=INK, fontsize=7 * scale * FONT_BOOST, ha=align, va="center",
                fontweight="bold")
    ax.set_xlim(0, 26)
    ax.set_ylim(0, 0.72)
    ax.set_xticks([0, 5, 10, 15, 20, 25])
    ax.set_xticklabels(["0", "5k", "10k", "15k", "20k", "25k"])
    ax.set_yticks([0, 0.2, 0.4, 0.6])
    ax.yaxis.grid(True)
    ax.set_axisbelow(True)
    ax.set_xlabel("model tokens per document")
    ax.set_ylabel("coverage")
    handles = [Line2D([0], [0], marker="o", color="none", mfc="white", mec=INK2, mew=1.2 * scale, ms=5 * scale, label="Direct")]
    handles += [Line2D([0], [0], marker=PERSONA_MARKER[p], color="none", mfc=INK2, mec="white", ms=5.6 * scale,
                       label=CONDITION_NAMES[p]) for p in PERSONAS]
    ax.legend(handles=handles, loc="upper right", bbox_to_anchor=(1.04, 1.02), handletextpad=0.1, borderaxespad=0.0,
              labelspacing=0.25, fontsize=7 * scale * min(FONT_BOOST, 1.2))
    save(fig, out, name)


# --------------------------------------------------------------------------- figure: rounds
def figure_rounds(rounds: pd.DataFrame, out: Path, scale: float, name: str = "fig_rounds", min_active: int = 10) -> None:
    fig, axes = plt.subplots(2, 3, figsize=(3.1 * scale, 1.95 * scale * HEIGHT_BOOST), sharex=True, sharey="row",
                             gridspec_kw={"hspace": 0.2, "wspace": 0.12})
    for col, persona in enumerate(PERSONAS):
        for model in MODELS:
            s = rounds[(rounds.model == model) & (rounds.condition == persona)].sort_values("round")
            color = MODEL_COLOR[model]
            # Share of dialogues that reach round r (zero after the longest dialogue has ended).
            reach = s.set_index("round").active_share.reindex(range(1, 10), fill_value=0.0)
            axes[0, col].plot(reach.index, reach.values, "-", color=color, lw=1.5 * scale)
            yielded = s[s.active_dialogues >= min_active]
            axes[1, col].plot(yielded["round"], yielded.eqr, "-o", color=color, lw=1.5 * scale, ms=3.4 * scale,
                              mec="white", mew=0.6 * scale)
        axes[0, col].set_title(CONDITION_NAMES[persona], fontweight="bold", loc="center")
        axes[1, col].set_xlabel("round")
        for row in (0, 1):
            axes[row, col].yaxis.grid(True)
            axes[row, col].set_axisbelow(True)
            axes[row, col].set_xlim(0.6, 9.4)
            axes[row, col].set_xticks([1, 3, 5, 7, 9])
    axes[0, 0].set_ylim(0, 1.05)
    axes[0, 0].set_yticks([0, 0.5, 1])
    axes[0, 0].set_ylabel("dialogues\nleft" if FONT_BOOST > 1 else "dialogues that\nreach the round")
    axes[1, 0].set_ylim(0, 0.72)
    axes[1, 0].set_yticks([0, 0.2, 0.4, 0.6])
    axes[1, 0].set_ylabel("EQR" if FONT_BOOST > 1 else "questions that\nadd information")
    handles = [Line2D([0], [0], color=MODEL_COLOR[m], lw=1.6 * scale, label=MODEL_NAMES[m].split("-")[0]) for m in MODELS]
    fig.legend(handles=handles, loc="lower center", ncol=3, bbox_to_anchor=(0.52, -0.15 - 0.25 * (FONT_BOOST - 1)), columnspacing=1.0, handlelength=1.3)
    save(fig, out, name)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--summary", type=Path, default=Path("results"))
    parser.add_argument("--tables", type=Path, default=Path("results"))
    parser.add_argument("--out", type=Path, default=Path("results"))
    parser.add_argument("--poster", action="store_true", help="Use larger type and write *_poster files.")
    args = parser.parse_args()

    d = load_runs(args.summary)
    rounds = pd.read_csv(args.tables / "rounds.csv")
    global FONT_BOOST, HEIGHT_BOOST
    scale, suffix = 1.0, ""
    if args.poster:
        FONT_BOOST, HEIGHT_BOOST, suffix = 1.36, 1.24, "_poster"
    style(scale)
    if not args.poster:  # the poster reuses the report version of the main figure at a larger size
        figure_main(d, args.out, scale, "fig_main")
    figure_cost(d, args.out, scale, "fig_cost" + suffix)
    figure_rounds(rounds, args.out, scale, "fig_rounds" + suffix)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
