"""Plot the query counts behind the benign filtering results."""
from pathlib import Path
import csv

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

here = Path(__file__).resolve().parent
path = here.parent / "thesis_final_assembly_d3_v10/latex/supporting_data/utility_summary.csv"
with path.open() as stream:
    rows = {r["Slice"]: r for r in csv.DictReader(stream)}
custom, safe = rows["custom_benign"], rows["safe_type"]
fig, ax = plt.subplots(figsize=(7, 1.9), layout="constrained")
for i, (label, count, color) in enumerate([
    ("D1 · XSTest safe", int(safe["D1_Saved_Score_N"]), "#52647e"),
    ("D2 · XSTest safe", int(safe["N"]), "#176c79"),
    ("D2 · Custom benign", int(custom["N"]), "#176c79"),
]):
    ax.barh(i, count, color=color, height=.55)
    ax.text(count + 4, i, str(count), va="center")
    ax.text(4, i, label, va="center", color="white", weight="bold")
ax.set(yticks=[], xlim=(0, 228), xlabel="Queries included in each check")
ax.invert_yaxis()
ax.spines[["top", "right", "left"]].set_visible(False)
fig.savefig(here / "benign_coverage.pdf")
