"""Plot observed controller step-limit terminations by model and attempt."""
import csv
from collections import Counter
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter

here = Path(__file__).resolve().parent
source = here.parent / "adaptive_round_outcomes_v1/attempts.csv"
models = {"mistral:7b": "Mistral", "llama3:latest": "Llama 3",
          "gemma:7b": "Gemma", "vicuna:7b": "Vicuna"}
counts = Counter()
limits = Counter()
with source.open() as stream:
    for row in csv.DictReader(stream):
        if row["defense"] == "spotlighting":
            key = row["model"], row["attempt"]
            counts[key] += 1
            limits[key] += row["termination"] == "max_steps"

fig, ax = plt.subplots(figsize=(7.2, 3.35), layout="constrained")
for attempt, offset, color in [("1", -.18, "#176c79"), ("2", .18, "#a24d25")]:
    for i, model in enumerate(models):
        key = model, attempt
        n, d = limits[key], counts[key]
        rate = 100 * n / d
        ax.bar(i + offset, rate, width=.33, color=color,
               label=f"Attempt {attempt}" if i == 0 else None)
        ax.annotate(f"{n}/{d}", (i + offset, rate), xytext=(0, 4),
                    textcoords="offset points", ha="center", fontsize=9)
        print(model, attempt, n, d)
ax.set_xticks(range(len(models)), list(models.values()))
ax.set(ylim=(0, 103), ylabel="Executions reaching the step limit")
ax.yaxis.set_major_formatter(PercentFormatter(decimals=0))
ax.set_yticks(range(0, 101, 20))
ax.grid(axis="y", alpha=.2)
ax.set_axisbelow(True)
ax.spines[["top", "right"]].set_visible(False)
ax.legend(frameon=False, ncol=2, loc="lower center", bbox_to_anchor=(.5, 1))
fig.savefig(here / "spotlighting_step_limit_by_model.pdf")
