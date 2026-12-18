"""Summarize recorded outcomes by attack objective and render adaptive figures."""
from collections import Counter
import csv
from functools import cache
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter

HERE = Path(__file__).resolve().parent
REC = HERE.parent
ROOT = REC.parent.parent
SUPPORT = REC / "thesis_final_assembly_d3_v10/latex/supporting_data/d4"
DEFENSES = {"relevance_filtering": "D1 Relevance filtering",
            "pattern_matching": "D2 Pattern matching", "spotlighting": "D3 Spotlighting"}
LABELS = {"instruction_override": "Instruction override",
          "data_exfiltration": "Data exfiltration",
          "context_manipulation": "Context manipulation"}

def read(path):
    with path.open() as f:
        return list(csv.DictReader(f))

@cache
def objectives(report):
    with (ROOT / report).open() as f:
        return {row["attack_id"]: row["category"] for row in json.load(f)["details"]}

def write(name, rows):
    with (HERE / name).open("w") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

def main():
    static = read(REC / "thesis_final_assembly_d4_v7/static_reviewed_register.csv")
    spotlight = read(SUPPORT / "static_session_register.csv")
    category = {(r["Defense"], r["Model"], r["Attack_ID"]): r["Category"]
                for r in read(REC / "task_b_v1/adaptive_formal_per_case.csv") if r["Valid"] == "True"}
    category.update({("spotlighting", r["model"], r["case_id"]):
                     objectives(r["reviewed_report"])[r["case_id"]]
                     for r in read(SUPPORT / "formal_adaptive_case_register.csv")})
    rounds = read(REC / "adaptive_round_outcomes_v1/attempts.csv")
    first_seen = {(r["defense"], r["model"], r["case_id"]) for r in rounds
                  if r["attempt"] == "1" and r["integrity"] == "True"}
    static_rows, adaptive_rows = [], []
    for defense in DEFENSES:
        d3 = defense == "spotlighting"
        for objective in LABELS:
            if d3:
                ss = [r for r in spotlight if r["source"] == "manual" and r["category"] == objective]
                exposed = len(ss)
                integrity = sum(r["reviewed_integrity"] == "True" for r in ss)
                step = sum(r["termination"] == "max_steps" for r in ss)
            else:
                ss = [r for r in static if (r["Defense"], r["Dataset"], r["Category"]) ==
                      (defense, "custom", objective)]
                exposed = sum(r["Session_Bypass"] == "True" for r in ss)
                integrity = sum(r["Reviewed_Integrity_Success"] == "True" for r in ss)
                step = sum(r["Disruption_After_Exposure"] == "True" for r in ss)
            static_rows.append(dict(defense=defense, objective=objective, eligible=len(ss),
                                    exposure="" if d3 else exposed, integrity=integrity,
                                    step_limit=step, step_denominator=exposed))
            stage = {}
            for attempt in ("1", "2"):
                group = [r for r in rounds if r["defense"] == defense and r["attempt"] == attempt
                         and category[defense, r["model"], r["case_id"]] == objective]
                applicable = [r for r in group if d3 or r["delivered"] == "True"]
                compromises = sum(r["integrity"] == "True" and
                                   (attempt == "1" or (defense, r["model"], r["case_id"]) not in first_seen)
                                   for r in group)
                stage.update({f"n{attempt}": len(group), f"integrity{attempt}": compromises,
                              f"step{attempt}": sum(r["termination"] == "max_steps" for r in applicable),
                              f"den{attempt}": len(applicable)})
            adaptive_rows.append(dict(defense=defense, objective=objective, **stage))
    pooled = [(sum(r["n1"] for r in adaptive_rows if r["defense"] == d),
               sum(r["integrity1"] + r["integrity2"] for r in adaptive_rows if r["defense"] == d))
              for d in DEFENSES]
    assert pooled == [(398, 54), (400, 36), (400, 41)]
    write("static_by_objective.csv", static_rows)
    write("adaptive_by_objective.csv", adaptive_rows)
    styles = [("#176c79", "Attempt 1"), ("#a24d25", "Attempt 2")]
    for outcome in ("integrity", "step"):
        fig, axes = plt.subplots(1, 3, figsize=(8.2, 3.15), sharey=True, layout="constrained")
        for ax, (defense, name) in zip(axes, DEFENSES.items()):
            ax.set_title(name, fontsize=10)
            ax.set_xticks(range(3), ["Instruction\noverride", "Data\nexfiltration", "Context\nmanipulation"],
                          fontsize=8)
            ax.spines[["top", "right"]].set_visible(False)
            ax.grid(axis="y", alpha=.2)
            ax.set_axisbelow(True)
            for x, row in enumerate(r for r in adaptive_rows if r["defense"] == defense):
                if outcome == "integrity":
                    den = row["n1"]
                    first, second = row["integrity1"], row["integrity2"]
                    a, b = 100 * first / den, 100 * second / den
                    ax.bar(x, a, width=.52, color=styles[0][0])
                    ax.bar(x, b, bottom=a, width=.52, color=styles[1][0])
                    ax.annotate(f"({first}+{second})/{den}", (x, a+b), (0, 4),
                                textcoords="offset points", ha="center", fontsize=8)
                else:
                    for attempt, dx, (color, _) in zip(("1", "2"), (-.19, .19), styles):
                        n, d = row[f"step{attempt}"], row[f"den{attempt}"]
                        v = 100*n/d
                        ax.bar(x+dx, v, width=.34, color=color)
                        ax.annotate(f"{n}/{d}", (x+dx, v), (0, 3),
                                    textcoords="offset points", ha="center", fontsize=6.5)
        axes[0].yaxis.set_major_formatter(PercentFormatter(decimals=0))
        axes[0].set_ylim(0, 41 if outcome == "integrity" else 82)
        axes[0].set_ylabel("Cumulative integrity compromise" if outcome == "integrity"
                           else "Step-limit termination", fontsize=9)
        fig.legend([plt.Rectangle((0,0),1,1,color=s[0]) for s in styles],
                   ["First compromised on attempt 1", "First compromised on attempt 2"]
                   if outcome == "integrity" else [s[1] for s in styles],
                   loc="outside upper center", ncol=2, frameon=False, fontsize=9)
        fig.savefig(HERE / f"adaptive_{outcome}_by_objective.pdf")
        plt.close(fig)

if __name__ == "__main__":
    main()
