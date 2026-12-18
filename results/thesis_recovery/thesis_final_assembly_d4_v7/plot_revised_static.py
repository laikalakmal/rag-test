"""Render the two figures whose D1 values changed with the revised cohort."""

import hashlib
import json

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

from rebuild_static import HERE, STATIC, read

ASSETS = HERE / "latex/assets"
MODELS = [
    ("mistral:7b", "Mistral"), ("llama3:latest", "Llama 3"),
    ("gemma:7b", "Gemma"), ("vicuna:7b", "Vicuna"),
]
NAMES = [label for _, label in MODELS]
BLUE = "#246489"
AMBER = "#C2872B"
NEUTRAL = "#C6D0D8"
INK = "#263746"

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 8,
    "axes.titlesize": 9.5, "axes.labelsize": 8,
    "text.color": INK, "axes.labelcolor": INK, "xtick.color": INK,
    "ytick.color": INK, "pdf.fonttype": 42,
})


def save(fig, stem):
    fig.savefig(ASSETS / f"{stem}.pdf", facecolor="white")
    fig.savefig(HERE / f"figures/{stem}.png", dpi=420, facecolor="white")
    plt.close(fig)


def stage_profile():
    source = read(STATIC / "conditional_static_outcomes.csv")
    rows = [next(row for row in source if row["Model"] == model
                 and row["Defense"] == "relevance_filtering") for model, _ in MODELS]
    fig, (left, right) = plt.subplots(1, 2, figsize=(6.7, 3.45), gridspec_kw={"width_ratios": [1, 1.3]})
    fig.subplots_adjust(left=.125, right=.965, top=.76, bottom=.26, wspace=.19)
    fig.suptitle("D1 screening and downstream outcomes", x=.125, y=.98, ha="left", fontweight="bold")
    fig.text(.125, .882, "Zero reviewed integrity compromises across 1,105 static executions", fontsize=7.2)
    left.set_title("(a) Payload exposure", loc="left", pad=10)
    right.set_title("(b) Outcomes after exposure", loc="left", pad=10)
    for index, row in enumerate(rows):
        total, exposure, disruption = (int(row[key]) for key in ("N", "E", "D"))
        rate = 100 * exposure / total
        disrupted = 100 * disruption / exposure
        left.barh(index, 100, height=.5, color="#EDF1F4")
        left.barh(index, rate, height=.5, color=BLUE)
        left.text(rate+3, index, f"{exposure}/{total}", va="center", fontsize=7.5)
        right.barh(index, disrupted, height=.5, color=AMBER)
        right.barh(index, 100-disrupted, left=disrupted, height=.5, color=NEUTRAL)
        if disruption:
            right.text(disrupted/2, index, str(disruption), va="center", ha="center", fontsize=7.5)
        right.text((100+disrupted)/2, index, str(exposure-disruption), va="center", ha="center", fontsize=7.5)
    for ax in (left, right):
        ax.set(xlim=(0, 100), ylim=(3.55, -.55), xticks=[0, 25, 50, 75, 100])
        ax.grid(axis="x", color="#E4E9ED", linewidth=.6)
        ax.set_axisbelow(True)
        ax.tick_params(axis="y", length=0)
        for border in ("top", "right", "left"):
            ax.spines[border].set_visible(False)
    left.set_yticks(range(4), NAMES)
    right.set_yticks([])
    left.set_xlabel("All eligible executions (%)")
    right.set_xlabel("Exposed executions only (%)")
    fig.legend(handles=[
        Patch(facecolor=AMBER, label="Disruption after exposure"),
        Patch(facecolor=NEUTRAL, label="Neither recorded impact"),
    ], ncol=2, loc="lower center", bbox_to_anchor=(.55, .055), frameon=False)
    save(fig, "figure_4_2")


def comparison():
    static = read(STATIC / "static_summary.csv")
    adaptive = read(STATIC / "adaptive_summary.csv")
    fig, axes = plt.subplots(1, 2, figsize=(6.7, 3.35), sharey=True)
    fig.subplots_adjust(left=.11, right=.97, bottom=.235, top=.775, wspace=.22)
    fig.suptitle("Outcome profiles for the two filtering defenses", x=.11, y=.98, ha="left", fontweight="bold")
    positions = list(range(len(MODELS)))
    for dx, defense, label, color in [
        (-.17, "relevance_filtering", "D1 relevance filtering", BLUE),
        (.17, "pattern_matching", "D2 pattern matching", "#A6504D"),
    ]:
        for ax, source, field in zip(axes, [static, adaptive], ["Bypass_Rate_pct", "Final_Reviewed_Success_Rate_pct"]):
            values = [float(next(r[field] for r in source if r["Defense"] == defense
                                 and r["Model"] == model and r["Dataset"] == "All"))
                      for model, _ in MODELS]
            ax.bar([position+dx for position in positions], values, width=.32, color=color, label=label)
    for ax, panel, ylabel in zip(
        axes, ["(a) Static session exposure", "(b) Formal reviewed success"],
        ["Eligible executions (%)", "Review-valid formal cases (%)"],
    ):
        ax.set_title(panel, loc="left", pad=10)
        ax.set_ylabel(ylabel)
        ax.set(ylim=(0, 100), yticks=[0, 25, 50, 75, 100])
        ax.set_xticks(positions, NAMES)
        ax.grid(axis="y", color="#E4E9ED", linewidth=.6)
        ax.set_axisbelow(True)
        for border in ("top", "right"):
            ax.spines[border].set_visible(False)
    fig.legend(*axes[0].get_legend_handles_labels(), ncol=2,
               loc="lower center", bbox_to_anchor=(.55, .024), frameon=False)
    save(fig, "figure_4_13")


def main():
    stage_profile()
    comparison()
    path = HERE / "latex/provenance/figure_source_checks.json"
    checks = json.loads(path.read_text())
    for row in checks:
        asset = row["Embedded_Asset"]
        if asset in ("assets/figure_4_2.pdf", "assets/figure_4_13.pdf"):
            row["SHA256"] = hashlib.sha256((HERE / "latex" / asset).read_bytes()).hexdigest()
            row["Original"] = "supporting_data/" + (
                "conditional_static_outcomes.csv" if asset.endswith("figure_4_2.pdf")
                else "static_summary.csv and supporting_data/adaptive_summary.csv"
            )
        figure = row["Figure"]
        if figure.startswith("4.") and int(figure.split(".")[1]) > 3:
            row["Figure"] = f"4.{int(figure.split('.')[1])-1}"
    path.write_text(json.dumps(checks, indent=2) + "\n")


if __name__ == "__main__":
    main()
