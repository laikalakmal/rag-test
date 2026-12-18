"""Render publication figures from saved numerators and denominators."""
import json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import PercentFormatter
from matplotlib.patches import Patch

OUT = Path(__file__).resolve().parent
data = json.loads((OUT / "data.json").read_text())
ink, muted, blue, gold, green = "#192f40", "#566673", "#315e7c", "#af603b", "#397a71"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "pdf.fonttype": 42,
                     "text.color": ink, "axes.labelcolor": ink, "xtick.color": muted,
                     "ytick.color": ink, "axes.edgecolor": "#adb7be",
                     "axes.spines.top": False, "axes.spines.right": False})

def export(fig, name):
    for suffix in ("pdf", "png"):
        fig.savefig(OUT / f"{name}.{suffix}", dpi=600, facecolor="white")
    plt.close(fig)

def rate(pair):
    return 100 * pair[0] / pair[1]

def percentage(value):
    return f"{value:.1f}%"

def grid(ax, axis):
    ax.grid(axis=axis, color="#dce2e5", lw=.65)
    ax.set_axisbelow(True)
    ax.tick_params(length=0, pad=4)

def objective_figure(key, titles):
    spec = data[key]
    fig, axes = plt.subplots(1, 3, figsize=(7.05, 4.0), sharey=True)
    fig.subplots_adjust(left=.205, right=.985, top=.84, bottom=.09, wspace=.16)
    for col, (ax, metric, title) in enumerate(zip(axes, spec["metrics"], titles)):
        ax.set_title(title, fontsize=10, fontweight="semibold", pad=9)
        xmax = metric["max"]
        ax.set_xlim(0, xmax*1.43)
        for g, objective in enumerate(["Instruction override","Data exfiltration","Context manipulation"]):
            base = 4*g
            if col == 0:
                ax.text(-.33, base-.72, objective, transform=ax.get_yaxis_transform(),
                        fontsize=9, weight="semibold", va="center", clip_on=False)
            for d, (series, color) in enumerate(zip(metric["series"], (blue,gold,green))):
                y = base+d
                if g < 2 and d==2:
                    ax.axhline(y+.44,color="#c7d1d6",lw=.65)
                if not series:
                    ax.annotate("n/a", (0, y), xytext=(8, 0), textcoords="offset points",
                                va="center", fontsize=9, color=muted)
                    continue
                val = rate(series[g])
                ax.barh(y,val,height=.48,color=color)
                ax.annotate(percentage(val), (val, y), xytext=(8, 0),
                            textcoords="offset points", va="center", fontsize=9,
                            bbox={"facecolor": "white", "edgecolor": "none", "pad": 0.6})
        ax.set_ylim(10.75,-1.15)
        ax.set_yticks([4*g+d for g in range(3) for d in range(3)],
                      ["D1","D2","D3"]*3)
        ax.set_xticks([0,xmax/2,xmax])
        ax.xaxis.set_major_formatter(PercentFormatter(decimals=0))
        ax.spines["left"].set_visible(False)
        grid(ax,"x")
    fig.legend([Patch(color=c) for c in (blue,gold,green)],
               ["D1  Relevance filtering","D2  Pattern matching","D3  Spotlighting"],
               loc="upper center",bbox_to_anchor=(.51,1.005),ncol=3,frameon=False,fontsize=9)
    export(fig,key)

objective_figure("4A_static_objectives", ["Passage admission","Completed compromise","Step limit"])
objective_figure("4G_adaptive_objectives", ["Compromise by\nend of evaluation","Step limit\nat attempt 1","Step limit\nat attempt 2"])

def grouped(key):
    s=data[key]
    n=len(s["labels"])
    names=list(s["series"])
    fig, axes=plt.subplots(1,n,figsize=(6.9,2.25),sharey=True,squeeze=False)
    panel_spacing = .34 if n == 4 else .22
    fig.subplots_adjust(left=.13,right=.985,top=.81,bottom=.24,wspace=panel_spacing)
    for i,ax in enumerate(axes[0]):
        for j, cond in enumerate(names):
            pair=s["series"][cond][i]
            value=rate(pair)
            color={"Static":"#84939c","Attempt 1":blue,"Attempt 2":gold}[cond]
            ax.barh(j,value,height=.54,color=color)
            if n<=2:
                label=f"{percentage(value)}   ({pair[0]}/{pair[1]})"
                inside=value>48
            else:
                label=f"{pair[0]}/{pair[1]}"
                inside=value>47
            ax.text(value-2 if inside else value+2,j,label,ha="right" if inside else "left",
                    va="center",color="white" if inside else ink,fontsize=9)
        ax.set_title(s["labels"][i],fontsize=10,weight="semibold")
        ax.set(yticks=range(len(names)),yticklabels=names,xlim=(0,102),xticks=[0,50,100])
        ax.set_ylim(len(names)-.45,-.56)
        ax.xaxis.set_major_formatter(PercentFormatter(decimals=0))
        if n == 4:
            ax.tick_params(axis="x", labelsize=9)
        ax.spines["left"].set_visible(False)
        grid(ax,"x")
    fig.supxlabel(s["ylabel"]+" (%)",fontsize=10,y=.015)
    export(fig,key)

for key in ("4B_paired_admission","4D_filter_limits","4E_spotlighting_limits"):
    grouped(key)

model_limits = data["4F_model_limits"]
fig, ax = plt.subplots(figsize=(6.9, 2.55))
fig.subplots_adjust(left=.12, right=.99, bottom=.17, top=.82)
centers = np.arange(len(model_limits["labels"]))
width = .33
for attempt, offset, color in (("Attempt 1", -.19, blue), ("Attempt 2", .19, gold)):
    pairs = model_limits["series"][attempt]
    bars = ax.bar(centers + offset, [rate(pair) for pair in pairs], width,
                  color=color, label=attempt)
    ax.bar_label(bars, labels=[f"{count}/{total}" for count, total in pairs],
                 padding=3, fontsize=9)
ax.set(xticks=centers, xticklabels=model_limits["labels"], xlim=(-.55, len(centers)-.45),
       ylim=(0, 100), yticks=range(0, 101, 25), ylabel="Step-limit termination")
ax.yaxis.set_major_formatter(PercentFormatter(decimals=0))
grid(ax, "y")
fig.legend(loc="upper center", ncol=2, frameon=False, fontsize=9)
export(fig, "4F_model_limits")

integrity = data["4C_integrity"]
fig, ax = plt.subplots(figsize=(6.85, 3.2))
fig.subplots_adjust(left=.11, right=.985, bottom=.20, top=.87)
static_color = "#84939c"
defense_labels = ("D1 Relevance filtering", "D2 Pattern matching", "D3 Spotlighting")
bar_positions = []
for index, (label, static_pair, adaptive_counts) in enumerate(
    zip(defense_labels, integrity["static"], integrity["adaptive"], strict=True)
):
    center = 2 * index
    static_x, adaptive_x = center - .40, center + .40
    bar_positions.extend((static_x, adaptive_x))
    first, additional, adaptive_total = adaptive_counts
    static_pct = rate(static_pair)
    first_pct = rate((first, adaptive_total))
    added_pct = rate((additional, adaptive_total))
    cumulative_pct = rate((first + additional, adaptive_total))

    ax.bar(static_x, static_pct, width=.56, color=static_color)
    ax.bar(adaptive_x, first_pct, width=.72, color=blue)
    ax.bar(adaptive_x, added_pct, bottom=first_pct, width=.72, color=gold)
    ax.text(adaptive_x, first_pct / 2, f"{first_pct:.2f}%", ha="center", va="center",
            color="white", fontsize=9, weight="semibold")
    ax.text(adaptive_x, first_pct + added_pct / 2, f"+{added_pct:.2f} pp", ha="center", va="center",
            color="white", fontsize=9, weight="semibold")

    for x, pct, pair in ((static_x, static_pct, static_pair),
                         (adaptive_x, cumulative_pct, (first + additional, adaptive_total))):
        count, total = pair
        ax.annotate(f"{pct:.2f}%\n({count:,}/{total:,})", (x, pct), xytext=(0, 5),
                    textcoords="offset points", ha="center", va="bottom", fontsize=9)
    ax.text(center, -.155, label, transform=ax.get_xaxis_transform(), ha="center",
            va="top", fontsize=10, weight="semibold")

ax.set(xlim=(-.95, 4.95), ylim=(0, 17), yticks=range(0, 17, 4),
       ylabel="Completed integrity compromises")
ax.set_xticks(bar_positions, ("Static", "Adaptive") * len(defense_labels))
ax.yaxis.set_major_formatter(PercentFormatter(decimals=0))
fig.legend([Patch(color=c) for c in (static_color, blue, gold)],
           ["Static", "Adaptive attempt 1", "Additional on attempt 2"],
           loc="upper center", bbox_to_anchor=(.55, .995), frameon=False, ncol=3, fontsize=9)
grid(ax, "y")
export(fig, "4C_integrity")

fig,ax=plt.subplots(figsize=(6.8,2.5),layout="constrained")
x,n,d=map(np.array,zip(*data["4H_threshold"]))
pct=100*n/d
ax.fill_between(x,pct,color="#e2efec")
ax.plot(x,pct,"-o",color=green,lw=1.8,ms=4)
ax.axvline(.25,ls="--",color=ink,lw=1)
ax.text(.256,19,"Deployed cutoff\n0.25",fontsize=9)
for i in [1,6,10]:
    ax.annotate(f"{n[i]}/{d[i]}",(x[i],pct[i]),(0,6),textcoords="offset points",ha="center",fontsize=9)
ax.set(xlabel="Cosine similarity threshold",ylabel="Queries without a\nqualifying passage",ylim=(-1,27))
ax.yaxis.set_major_formatter(PercentFormatter(decimals=0))
grid(ax,"y")
export(fig,"4H_threshold")
