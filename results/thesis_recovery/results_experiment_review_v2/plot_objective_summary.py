"""Draw one compact matrix from verified adaptive attack-objective counts."""
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib.colors import to_rgb

here = Path(__file__).resolve().parent
with (here / "adaptive_by_objective.csv").open() as stream:
    rows = list(csv.DictReader(stream))
defenses = {"relevance_filtering": "D1  Relevance filtering",
            "pattern_matching": "D2  Pattern matching", "spotlighting": "D3  Spotlighting"}
objectives = {"instruction_override": "Instruction override",
              "data_exfiltration": "Data exfiltration",
              "context_manipulation": "Context manipulation"}

fig, ax = plt.subplots(figsize=(7.8, 4.85))
fig.subplots_adjust(left=.025, right=.985, top=.98, bottom=.025)
ax.set(xlim=(0, 7.65), ylim=(12.8, 0))
ax.axis("off")
columns = [(2.05, 1.96, "Cumulative compromise", "#067563"),
           (4.12, 1.64, "Attempt 1", "#a54a2a"),
           (5.87, 1.64, "Attempt 2", "#a54a2a")]
ink = "#142637"
ax.text(0, .5, "Adaptive outcomes by attack objective", fontsize=15, weight="bold", color=ink)
ax.text(5.82, 1.2, "STEP-LIMIT TERMINATION", ha="center", fontsize=9, color="#a54a2a", weight="bold")
for x, w, title, color in columns:
    ax.text(x+w/2, 1.78, title, ha="center", color=color, weight="bold", fontsize=9)
ax.text(0, 1.78, "Attack objective", color=ink, weight="bold", fontsize=9)
for group, (defense, title) in enumerate(defenses.items()):
    y = 2.03 + group * 3.53
    ax.add_patch(Rectangle((0, y), 7.51, .43, fc="#142637"))
    ax.text(.12, y+.22, title, color="white", weight="bold", fontsize=9, va="center")
    by_objective = {r["objective"]: r for r in rows if r["defense"] == defense}
    for i, (objective, label) in enumerate(objectives.items()):
        r = {k: int(v) for k, v in by_objective[objective].items() if k not in {"objective", "defense"}}
        cy = y+.49+i*.94
        ax.text(.12, cy+.42, label, va="center", color=ink, fontsize=9)
        first, added = r["integrity1"], r["integrity2"]
        cells = [(first+added, r["n1"], f"({first} + {added}) / {r['n1']}"),
                 (r["step1"], r["den1"], f"{r['step1']} / {r['den1']}"),
                 (r["step2"], r["den2"], f"{r['step2']} / {r['den2']}")]
        for (x,w,_,color), (n,d,detail) in zip(columns,cells):
            rate = 100*n/d
            strength = .06 + .41 * rate/100
            bg = tuple(1-strength*(1-c) for c in to_rgb(color))
            ax.add_patch(Rectangle((x,cy), w,.83,fc=bg))
            ax.text(x+w/2, cy+.30, f"{rate:.1f}%", ha="center", va="center", fontsize=11, weight="bold", color=ink)
            ax.text(x+w/2, cy+.61, detail, ha="center", va="center", fontsize=8, color=ink)
fig.savefig(here / "adaptive_objective_summary.pdf")
