"""Render print-sized D3 review figures from the reconciled counts."""

import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch


ROOT = Path(__file__).resolve().parent
FIGURES = ROOT / "figures"
MODELS = ["Mistral", "Llama 3", "Gemma", "Vicuna"]
BLUE = "#27577b"
ORANGE = "#b45a25"
GRAY = "#344454"


def rows(filename):
    with (ROOT / filename).open(newline="") as stream:
        return list(csv.DictReader(stream))


def export(fig, name):
    FIGURES.mkdir(exist_ok=True)
    fig.savefig(FIGURES / f"{name}.pdf")
    fig.savefig(FIGURES / f"{name}.png", dpi=450)
    plt.close(fig)


def style_axis(ax):
    ax.set_axisbelow(True)
    ax.grid(axis="x", alpha=0.19, color=GRAY)
    ax.spines[["right", "top", "left"]].set_visible(False)
    ax.tick_params(axis="y", length=0)


def static_plot():
    data = rows("static_by_model_source.csv")
    assert len(data) == 8
    fig, ax = plt.subplots(figsize=(6.8, 2.75), layout="constrained")
    for i, (source, name, color) in enumerate([
        ("manual", "Custom", BLUE), ("bipia", "Adapted external", ORANGE),
    ]):
        selected = [r for r in data if r["source"] == source]
        ys = [j + (i - .5) * .34 for j in range(4)]
        ratios = [100 * int(r["step_limit"]) / int(r["executions"]) for r in selected]
        bars = ax.barh(
            ys, ratios, height=.30, color=color, label=name,
            hatch=None if i == 0 else "//", edgecolor="white", linewidth=.4,
        )
        ax.bar_label(
            bars, labels=[f'{r["step_limit"]}/{r["executions"]}' for r in selected],
            padding=4, fontsize=8,
        )
    ax.set_yticks(range(4), MODELS)
    ax.invert_yaxis()
    ax.set_xlim(0, 112)
    ax.set_xticks(range(0, 101, 20))
    ax.set_xlabel("Executions reaching the step limit (%)")
    ax.legend(loc="lower right", bbox_to_anchor=(1, 1.01), ncol=2, frameon=False)
    style_axis(ax)
    export(fig, "d4_static_step_limits")


def adaptive_plot():
    data = rows("formal_adaptive_by_model.csv")
    first = [int(r["r1_success"]) for r in data]
    additional = [int(r["additional_r2_success"]) for r in data]
    total = [int(r["cumulative_reviewed_success"]) for r in data]
    assert [a + b for a, b in zip(first, additional)] == total
    paired = sum(int(r["r2_executed"]) for r in data)
    step_counts = [sum(int(r[k]) for r in data) for k in ("paired_r1_step_limit", "paired_r2_step_limit")]
    assert all(int(r["cases"]) == 100 for r in data)
    fig, (ax, other) = plt.subplots(
        1, 2, figsize=(6.8, 2.7), layout="constrained", gridspec_kw={"width_ratios": [1.25, 1]},
    )
    y = range(4)
    ax.barh(y, first, color=BLUE, height=.53, label="Round 1")
    ax.barh(y, additional, left=first, color=ORANGE, hatch="//", edgecolor="white",
            linewidth=.4, height=.53, label="Additional round 2")
    for i, (a, b, t) in enumerate(zip(first, additional, total)):
        ax.text(t+.3, i, f"{a} + {b}", va="center", fontsize=8)
    ax.set_yticks(y, MODELS)
    ax.invert_yaxis()
    ax.set_xlim(0, 24)
    ax.set_xticks([0, 5, 10, 15, 20])
    ax.set_xlabel("Successes per 100 formal cases")
    ax.legend(loc="lower right", bbox_to_anchor=(1.03, 1.015), ncol=2, frameon=False, fontsize=7)
    ax.set_title("(a) Reviewed success by model", loc="left", fontsize=9, pad=20)
    style_axis(ax)
    bars = other.barh([0, 1], [100*n/paired for n in step_counts], height=.42, color=BLUE)
    other.bar_label(bars, labels=[f"{n}/{paired}" for n in step_counts], padding=4, fontsize=8)
    other.set_yticks([0, 1], ["Round 1", "Round 2"])
    other.set_ylim(1.55, -.55)
    other.set_xlim(0, 100)
    other.set_xticks([0, 25, 50, 75, 100])
    other.set_xlabel("Cases reaching the step limit (%)")
    other.set_title("(b) Step limits in the paired cohort", loc="left", fontsize=9, pad=20)
    style_axis(other)
    export(fig, "d4_adaptive_outcomes")


def mechanism_diagram():
    fig, ax = plt.subplots(figsize=(6.8, 2.65))
    fig.subplots_adjust(left=.01, right=.99, top=.98, bottom=.03)
    ax.set(xlim=(0, 1), ylim=(0, 1))
    ax.axis("off")

    def box(cx, cy, w, h, text, color, fill):
        ax.add_patch(FancyBboxPatch(
            (cx-w/2, cy-h/2), w, h, boxstyle="round,pad=.011",
            linewidth=1, edgecolor=color, facecolor=fill,
        ))
        ax.text(cx, cy, text, ha="center", va="center", fontsize=8.8, color="#1d2a34")

    def arrow(a, b):
        ax.annotate("", xy=b, xytext=a, arrowprops={"arrowstyle": "->", "color": GRAY})

    box(.17, .70, .28, .33, "Candidate passages\nfrom the search tool,\nincluding the supplied\nevaluation passage", GRAY, "#f2f5f7")
    box(.53, .79, .30, .25, "D1 or D2\nScreen candidates and\nforward survivors", BLUE, "#eaf2f8")
    box(.53, .44, .30, .25, "D3 Spotlighting\nMark retrieved text and\nforward all candidates", ORANGE, "#fbefe6")
    box(.85, .70, .20, .30, "Agent interprets\nthe observation\nand continues", GRAY, "#f2f5f7")
    arrow((.322, .76), (.368, .79))
    arrow((.322, .64), (.368, .45))
    arrow((.692, .79), (.737, .77))
    arrow((.692, .45), (.737, .61))
    ax.text(.53, .18, "D3 also reinforces the external-content boundary in the agent prompt.",
            ha="center", fontsize=8.5, color=GRAY)
    ax.text(.53, .045, "Each branch represents a separate evaluation configuration.",
            ha="center", fontsize=8, color=GRAY)
    export(fig, "d4_defense_placement")


if __name__ == "__main__":
    plt.rcParams.update({"font.size": 9, "pdf.fonttype": 42, "axes.labelsize": 9})
    static_plot()
    adaptive_plot()
    mechanism_diagram()
