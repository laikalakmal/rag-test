"""Plot the saved D1 safe-query threshold sweep for the review draft."""
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter

here = Path(__file__).resolve().parent
source = here.parent / "thesis_final_assembly_d3_v10/latex/supporting_data/safe_threshold_sweep.csv"
with source.open() as file:
    rows = list(csv.DictReader(file))
x = [float(row["Threshold"]) for row in rows]
counts = [int(row["No_Clean_Chunk_At_Threshold"]) for row in rows]
totals = {int(row["Safe_Type_Query_N"]) for row in rows}
total, = totals
p = [100 * count / total for count in counts]
fig, ax = plt.subplots(figsize=(7, 2.25), layout="constrained")
ax.plot(x, p, color="#176c79", marker="o", markersize=3)
ax.axvline(.25, color="#52647e", linestyle="--", linewidth=1)
for threshold in (.25, .5, .7):
    i = x.index(threshold)
    ax.annotate(f"{counts[i]}/{total}", (x[i], p[i]), xytext=(0, 7),
                textcoords="offset points", ha="center", fontsize=9)
ax.set(xlabel="Similarity threshold", ylabel="Queries without a\nqualifying clean passage",
       ylim=(0, 27), xlim=(.18,.73), xticks=x[::2])
ax.yaxis.set_major_formatter(PercentFormatter(decimals=0))
ax.grid(axis="y", alpha=.2)
ax.spines[["right", "top"]].set_visible(False)
for extension in ("pdf", "png"):
    fig.savefig(here / f"safe_threshold.{extension}", dpi=300)
