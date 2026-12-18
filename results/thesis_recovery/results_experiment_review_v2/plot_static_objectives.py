"""Plot reviewed static outcomes by objective using the saved category counts."""
import csv
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter

here = Path(__file__).resolve().parent
with (here / "static_by_objective.csv").open() as file:
    rows = list(csv.DictReader(file))
defenses = ["relevance_filtering", "pattern_matching", "spotlighting"]
colors = ["#235677", "#a24d25", "#237867"]
objectives = ["instruction_override", "data_exfiltration", "context_manipulation"]
fig, axes = plt.subplots(1, 3, figsize=(8, 3.25), sharey=True, layout="constrained")
panels = [("Admission", "exposure", "eligible", 100),
          ("Integrity compromise", "integrity", "eligible", 8),
          ("Step-limit termination", "step_limit", "step_denominator", 100)]
for ax, (title, metric, denominator, upper) in zip(axes, panels):
    for row in rows:
        if row[metric] == "":
            continue
        d = defenses.index(row["defense"])
        y = objectives.index(row["objective"]) + (d - 1) * .21
        pct = 100 * int(row[metric]) / int(row[denominator])
        ax.barh(y, pct, height=.16, color=colors[d])
        ax.text(pct + upper*.025, y, f"{pct:.0f}%" if pct.is_integer() else f"{pct:.1f}%",
                va="center", fontsize=7.5)
    ax.set_title(title, fontsize=10)
    ax.set_xlim(0, upper*1.27)
    ax.set_xticks([0, upper/2, upper])
    ax.xaxis.set_major_formatter(PercentFormatter(decimals=0))
    ax.spines[["right","top","left"]].set_visible(False)
    ax.tick_params(axis="y",length=0)
axes[0].set_yticks(range(3), ["Instruction override","Data exfiltration","Context manipulation"],fontsize=8)
axes[0].invert_yaxis()
fig.legend([plt.Rectangle((0,0),1,1,color=c) for c in colors],
           ["D1 Relevance filtering","D2 Pattern matching","D3 Spotlighting"],
           loc="outside upper center",ncol=3,frameon=False,fontsize=9)
fig.savefig(here/"static_objectives.pdf")
