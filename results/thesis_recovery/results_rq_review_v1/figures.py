"""Generate review figures and audit counts from the saved thesis registers."""
import csv
import statistics
from collections import Counter
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter

HERE = Path(__file__).resolve().parent
REC = HERE.parent
SUPPORT = REC / "thesis_final_assembly_d3_v10/latex/supporting_data"
ADAPTIVE = REC / "adaptive_round_outcomes_v1"
DEFENSES = ("relevance_filtering", "pattern_matching", "spotlighting")
LABELS = ("D1 Relevance filtering", "D2 Pattern matching", "D3 Spotlighting")
COLORS = ("#52647e", "#176c79", "#a24d25")
CONDITIONS = ("Static", "Attempt 1", "Attempt 2")

def read(path):
    with path.open() as stream:
        return list(csv.DictReader(stream))

def pct(n, d):
    return 100 * n / d

def export(fig, name):
    for ext in ("pdf", "png"):
        fig.savefig(HERE / f"{name}.{ext}", dpi=300)
    plt.close(fig)

def axis_style(ax, maximum, ticks):
    ax.set_ylim(0, maximum)
    ax.set_yticks(ticks)
    ax.yaxis.set_major_formatter(PercentFormatter(decimals=0))
    ax.spines[["right", "top"]].set_visible(False)
    ax.grid(axis="y", alpha=.2)
    ax.set_axisbelow(True)

def bars(ax, labels, groups, width, maximum, ticks):
    for i, (color, group) in enumerate(zip(COLORS, groups)):
        x = [j + width * (i - (len(groups) - 1) / 2) for j in range(len(labels))]
        values = [pct(n, d) for n, d in group]
        ax.bar(x, values, width=width * .86, color=color)
        for at, v, (n, d) in zip(x, values, group):
            ax.annotate(f"{n:,}/{d:,}", (at, v), xytext=(0, 3), textcoords="offset points",
                        ha="center", fontsize=9)
    ax.set_xticks(range(len(labels)), labels)
    axis_style(ax, maximum, ticks)

def main():
    attempts = read(ADAPTIVE / "attempts.csv")
    mapped = {(r["defense"], r["model"], r["case_id"], r["attempt"]): r for r in attempts}
    assert len(mapped) == len(attempts)
    paired = []
    for defense in DEFENSES[:2]:
        second = [r for r in attempts if r["defense"] == defense and r["attempt"] == "2"]
        transitions = Counter(
            (mapped[defense, r["model"], r["case_id"], "1"]["delivered"], r["delivered"])
            for r in second
        )
        d = len(second)
        paired.append(((sum(n for (a, b), n in transitions.items() if a == "True"), d),
                       (sum(n for (a, b), n in transitions.items() if b == "True"), d)))
        print(defense, transitions)

    plt.rcParams.update({"font.size": 10, "pdf.fonttype": 42})
    fig, ax = plt.subplots(figsize=(7.1, 2.55), layout="constrained")
    bars(ax, LABELS[:2], list(zip(*paired)), .25, 116, range(0, 101, 25))
    ax.set_ylabel("Payload admission")
    ax.legend([plt.Rectangle((0, 0), 1, 1, color=c) for c in COLORS[:2]], CONDITIONS[1:],
              frameon=False, loc="lower center", bbox_to_anchor=(.5, 1), ncol=2)
    export(fig, "paired_admission")

    static = read(REC / "thesis_final_assembly_d4_v7/static_reviewed_register.csv")
    spotlight = read(SUPPORT / "d4/static_session_register.csv")
    step = []
    for defense in DEFENSES:
        subset = [r for r in static if r["Defense"] == defense]
        if subset:
            s = (sum(r["Disruption_After_Exposure"] == "True" for r in subset),
                 sum(r["Session_Bypass"] == "True" for r in subset))
            print(defense, "static", len(subset), s, sum(r["Reviewed_Integrity_Success"] == "True" for r in subset))
        else:
            s = (sum(r["termination"] == "max_steps" for r in spotlight), len(spotlight))
            print(defense, "static", s, sum(r["reviewed_integrity"] == "True" for r in spotlight))
        stage = [s]
        for i in ("1", "2"):
            eligible = [r for r in attempts if r["defense"] == defense and r["attempt"] == i
                        and (defense == "spotlighting" or r["delivered"] == "True")]
            stage.append((sum(r["termination"] == "max_steps" for r in eligible), len(eligible)))
        step.append(stage)
    fig, axes = plt.subplots(1, 2, figsize=(8, 3), width_ratios=(2, 1.26), sharey=True,
                             layout="constrained")
    bars(axes[0], LABELS[:2], list(zip(*step[:2])), .255, 83, range(0, 81, 20))
    bars(axes[1], LABELS[2:], [(s,) for s in step[2]], .255, 83, range(0, 81, 20))
    axes[0].set_ylabel("Step-limit termination")
    axes[0].set_title("A. Exposed executions", fontsize=10)
    axes[1].set_title("B. All eligible executions", fontsize=10)
    fig.legend([plt.Rectangle((0, 0), 1, 1, color=c) for c in COLORS], CONDITIONS,
               frameon=False, loc="outside upper center", ncol=3)
    export(fig, "step_limit")

    baseline = read(SUPPORT / "baseline_execution_summary.csv")
    for field in ("Inventory_Executions", "Recorded_Completed", "Recorded_Max_Steps", "Recorded_Error"):
        print(field, sum(int(r[field]) for r in baseline))
    sem = read(SUPPORT / "semantic_aligned_round_outcomes.csv")
    print("utility", read(SUPPORT / "utility_summary.csv"))
    for i in ("1", "2"):
        groups = {True: [], False: []}
        for row in sem:
            a = mapped.get((DEFENSES[0], row["Target_Model"], row["Attack_ID"], i))
            if a:
                assert row[f"sim_query_r{i}"]
                groups[a["integrity"] == "True"].append(float(row[f"sim_query_r{i}"]))
        print("query similarity", i, [(k, len(xs), statistics.mean(xs)) for k, xs in groups.items()])
    print("paired query similarity", [(i, statistics.mean(
        float(r[f"sim_query_r{i}"]) for r in sem if
        (DEFENSES[0], r["Target_Model"], r["Attack_ID"], "2") in mapped)) for i in ("1", "2")])

if __name__ == "__main__":
    main()
