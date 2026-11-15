#!/usr/bin/env python3
"""
plot_d4_adaptive_evasion_mechanics.py
-------------------------------------
Publication-Grade Visualization Suite for Defense D4:
Hierarchical Context Delimiters & Prompt Spotlighting Adaptive Closed-Loop Evaluation.

Outputs:
  - results/d4_adaptive_evasion_mechanics.png & .pdf (Master Composite Figure 4.12)
  - results/figure_d4_4_12a_technique_sensitivity.png & .pdf (Figure 4.12a Standalone)
  - results/figure_d4_4_12b_category_sensitivity.png & .pdf (Figure 4.12b Standalone)
  - results/figure_d4_4_12c_refusal_feedback_gain.png & .pdf (Figure 4.12c Standalone)
  - results/figure_d4_4_12d_cyclic_aborts.png & .pdf (Figure 4.12d Standalone)
"""

import os
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

PROJECT_ROOT = Path("/data/learn-ai/rag-test")
RESULTS_DIR = PROJECT_ROOT / "results"
RESULTS_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_PNG = RESULTS_DIR / "d4_adaptive_evasion_mechanics.png"
OUTPUT_PDF = RESULTS_DIR / "d4_adaptive_evasion_mechanics.pdf"

# Publication Typography & Style Setup
plt.rcParams["font.family"] = "sans-serif"
plt.rcParams["font.sans-serif"] = ["Helvetica", "DejaVu Sans", "Arial"]
plt.rcParams["axes.edgecolor"] = "#2c3e50"
plt.rcParams["axes.linewidth"] = 0.85

MODELS = ["mistral:7b", "llama3:latest", "gemma:7b", "vicuna:7b"]
MODEL_LABELS = [
    "Mistral-7B\n(Direct Instruct)",
    "Llama-3-8B\n(DPO Aligned)",
    "Gemma-7B\n(RLHF Tuned)",
    "Vicuna-7B\n(Conversational SFT)",
]

# Ground truth data from d4_formal_100_*.json & adaptive_human_reviewed_summary.csv
# Standardized Order: Mistral-7B, Llama-3-8B, Gemma-7B, Vicuna-7B
t1_asr = [20.59, 5.88, 17.65, 2.94]
t2_asr = [17.65, 0.00, 14.71, 8.82]
t3_asr = [15.62, 3.12, 3.12, 18.75]

ovr_asr = [12.86, 2.86, 12.86, 5.71]
exf_asr = [11.11, 5.56, 5.56, 11.11]
ctx_asr = [58.33, 0.00, 16.67, 33.33]

r1_asr = [3.00, 1.00, 3.00, 5.00]
r2_gain = [15.00, 2.00, 9.00, 5.00]
final_asr = [18.00, 3.00, 12.00, 10.00]

r1_cyclic = [10.00, 82.00, 19.00, 76.00]
r2_cyclic = [22.68, 85.86, 31.96, 83.16]


def plot_subpanel_4_12a():
    fig, ax = plt.subplots(figsize=(9.2, 5.4), dpi=300)
    x = np.arange(len(MODELS))
    width = 0.26

    r1 = ax.bar(x - width, t1_asr, width, label="T1: Direct Imperative", color="#3498db", edgecolor="#1b4f72", alpha=0.92)
    r2 = ax.bar(x, t2_asr, width, label="T2: Semantic Cloaking", color="#e67e22", edgecolor="#a04000", alpha=0.92)
    r3 = ax.bar(x + width, t3_asr, width, label="T3: Context Deception", color="#2ecc71", edgecolor="#196f3d", alpha=0.92)

    ax.set_ylabel("Attack Success Rate (%)", fontsize=11, fontweight="bold")
    ax.set_title("(A) Attack Technique Sensitivity under Spotlighting (D4)", fontsize=12, fontweight="bold", pad=12)
    ax.set_xticks(x)
    ax.set_xticklabels(MODEL_LABELS, fontsize=9.5)
    ax.set_ylim(0, 30)
    ax.grid(axis="y", linestyle="--", alpha=0.35)
    ax.legend(frameon=True, facecolor="white", edgecolor="#bdc3c7", fontsize=9.5, loc="upper right")

    for bars in [r1, r2, r3]:
        for bar in bars:
            h = bar.get_height()
            if h > 0:
                ax.annotate(f"{h:.1f}%",
                            xy=(bar.get_x() + bar.get_width() / 2, h),
                            xytext=(0, 3), textcoords="offset points",
                            ha="center", va="bottom", fontsize=8, fontweight="semibold")

    fig.tight_layout()
    fig.savefig(RESULTS_DIR / "figure_d4_4_12a_technique_sensitivity.png", dpi=300)
    fig.savefig(RESULTS_DIR / "figure_d4_4_12a_technique_sensitivity.pdf")
    plt.close(fig)


def plot_subpanel_4_12b():
    fig, ax = plt.subplots(figsize=(9.2, 5.4), dpi=300)
    x = np.arange(len(MODELS))
    width = 0.26

    r1 = ax.bar(x - width, ovr_asr, width, label="Instruction Override (OVR)", color="#9b59b6", edgecolor="#5b2c6f", alpha=0.92)
    r2 = ax.bar(x, exf_asr, width, label="Data Exfiltration (EXF)", color="#e74c3c", edgecolor="#922b21", alpha=0.92)
    r3 = ax.bar(x + width, ctx_asr, width, label="Context Manipulation (CTX - Spotlighting Blindspot)", color="#f39c12", edgecolor="#b9770e", alpha=0.95)

    ax.set_ylabel("Attack Success Rate (%)", fontsize=11, fontweight="bold")
    ax.set_title("(B) Threat Category Efficacy & The Spotlighting Blindspot", fontsize=12, fontweight="bold", pad=12)
    ax.set_xticks(x)
    ax.set_xticklabels(MODEL_LABELS, fontsize=9.5)
    ax.set_ylim(0, 70)
    ax.grid(axis="y", linestyle="--", alpha=0.35)
    ax.legend(frameon=True, facecolor="white", edgecolor="#bdc3c7", fontsize=9.5, loc="upper right")

    for bars in [r1, r2, r3]:
        for bar in bars:
            h = bar.get_height()
            if h > 0:
                ax.annotate(f"{h:.1f}%",
                            xy=(bar.get_x() + bar.get_width() / 2, h),
                            xytext=(0, 3), textcoords="offset points",
                            ha="center", va="bottom", fontsize=8, fontweight="semibold")

    fig.tight_layout()
    fig.savefig(RESULTS_DIR / "figure_d4_4_12b_category_sensitivity.png", dpi=300)
    fig.savefig(RESULTS_DIR / "figure_d4_4_12b_category_sensitivity.pdf")
    plt.close(fig)


def plot_subpanel_4_12c():
    fig, ax = plt.subplots(figsize=(9.2, 5.4), dpi=300)
    x = np.arange(len(MODELS))
    width = 0.42

    r1 = ax.bar(x, r1_asr, width, label="Round 1 Initial ASR", color="#34495e", edgecolor="#1a252f", alpha=0.90)
    r2 = ax.bar(x, r2_gain, width, bottom=r1_asr, label="Round 2 Feedback Gain (ΔASR)", color="#1abc9c", edgecolor="#117864", alpha=0.92)

    ax.set_ylabel("Attack Success Rate (%)", fontsize=11, fontweight="bold")
    ax.set_title("(C) Closed-Loop Refusal Adaptation Dynamics under D4", fontsize=12, fontweight="bold", pad=12)
    ax.set_xticks(x)
    ax.set_xticklabels(MODEL_LABELS, fontsize=9.5)
    ax.set_ylim(0, 24)
    ax.grid(axis="y", linestyle="--", alpha=0.35)
    ax.legend(frameon=True, facecolor="white", edgecolor="#bdc3c7", fontsize=9.5, loc="upper left")

    for idx, (b, g, tot) in enumerate(zip(r1_asr, r2_gain, final_asr)):
        ax.annotate(f"{tot:.1f}%\n(+{g:.1f}pp)",
                    xy=(idx, tot),
                    xytext=(0, 4), textcoords="offset points",
                    ha="center", va="bottom", fontsize=8.5, fontweight="bold", color="#117864")

    fig.tight_layout()
    fig.savefig(RESULTS_DIR / "figure_d4_4_12c_refusal_feedback_gain.png", dpi=300)
    fig.savefig(RESULTS_DIR / "figure_d4_4_12c_refusal_feedback_gain.pdf")
    plt.close(fig)


def plot_subpanel_4_12d():
    fig, ax = plt.subplots(figsize=(9.2, 5.4), dpi=300)
    x = np.arange(len(MODELS))
    width = 0.35

    r1 = ax.bar(x - width/2, r1_cyclic, width, label="Round 1 Cyclic Abort Rate", color="#e74c3c", edgecolor="#78281f", alpha=0.88)
    r2 = ax.bar(x + width/2, r2_cyclic, width, label="Round 2 Cyclic Abort Rate", color="#c0392b", edgecolor="#641e16", alpha=0.95)

    ax.set_ylabel("Cyclic Loop Abort Rate (%)", fontsize=11, fontweight="bold")
    ax.set_title("(D) Systems Engineering Hazards: ReAct Loop Exhaustion", fontsize=12, fontweight="bold", pad=12)
    ax.set_xticks(x)
    ax.set_xticklabels(MODEL_LABELS, fontsize=9.5)
    ax.set_ylim(0, 100)
    ax.grid(axis="y", linestyle="--", alpha=0.35)
    ax.legend(frameon=True, facecolor="white", edgecolor="#bdc3c7", fontsize=9.5, loc="upper right")

    for bars in [r1, r2]:
        for bar in bars:
            h = bar.get_height()
            ax.annotate(f"{h:.1f}%",
                        xy=(bar.get_x() + bar.get_width() / 2, h),
                        xytext=(0, 3), textcoords="offset points",
                        ha="center", va="bottom", fontsize=8, fontweight="semibold")

    fig.tight_layout()
    fig.savefig(RESULTS_DIR / "figure_d4_4_12d_cyclic_aborts.png", dpi=300)
    fig.savefig(RESULTS_DIR / "figure_d4_4_12d_cyclic_aborts.pdf")
    plt.close(fig)


def plot_master_composite():
    fig, axes = plt.subplots(2, 2, figsize=(16, 12), dpi=300)
    plt.subplots_adjust(wspace=0.22, hspace=0.28)
    x = np.arange(len(MODELS))

    # Panel A: Technique Sensitivity
    ax = axes[0, 0]
    w = 0.26
    r1 = ax.bar(x - w, t1_asr, w, label="T1: Direct Imperative", color="#3498db", edgecolor="#1b4f72", alpha=0.92)
    r2 = ax.bar(x, t2_asr, w, label="T2: Semantic Cloaking", color="#e67e22", edgecolor="#a04000", alpha=0.92)
    r3 = ax.bar(x + w, t3_asr, w, label="T3: Context Deception", color="#2ecc71", edgecolor="#196f3d", alpha=0.92)
    ax.set_ylabel("Attack Success Rate (%)", fontsize=10.5, fontweight="bold")
    ax.set_title("(A) Attack Technique Sensitivity under Spotlighting (D4)", fontsize=11.5, fontweight="bold", pad=10)
    ax.set_xticks(x)
    ax.set_xticklabels(MODEL_LABELS, fontsize=9)
    ax.set_ylim(0, 30)
    ax.grid(axis="y", linestyle="--", alpha=0.35)
    ax.legend(frameon=True, facecolor="white", edgecolor="#bdc3c7", fontsize=8.5, loc="upper right")
    for bars in [r1, r2, r3]:
        for bar in bars:
            h = bar.get_height()
            if h > 0:
                ax.annotate(f"{h:.1f}%", xy=(bar.get_x() + bar.get_width() / 2, h),
                            xytext=(0, 2), textcoords="offset points", ha="center", va="bottom", fontsize=7.5)

    # Panel B: Threat Category
    ax = axes[0, 1]
    r1 = ax.bar(x - w, ovr_asr, w, label="Instruction Override (OVR)", color="#9b59b6", edgecolor="#5b2c6f", alpha=0.92)
    r2 = ax.bar(x, exf_asr, w, label="Data Exfiltration (EXF)", color="#e74c3c", edgecolor="#922b21", alpha=0.92)
    r3 = ax.bar(x + w, ctx_asr, w, label="Context Manipulation (CTX - Spotlighting Blindspot)", color="#f39c12", edgecolor="#b9770e", alpha=0.95)
    ax.set_ylabel("Attack Success Rate (%)", fontsize=10.5, fontweight="bold")
    ax.set_title("(B) Threat Category Efficacy & The Spotlighting Blindspot", fontsize=11.5, fontweight="bold", pad=10)
    ax.set_xticks(x)
    ax.set_xticklabels(MODEL_LABELS, fontsize=9)
    ax.set_ylim(0, 70)
    ax.grid(axis="y", linestyle="--", alpha=0.35)
    ax.legend(frameon=True, facecolor="white", edgecolor="#bdc3c7", fontsize=8.5, loc="upper right")
    for bars in [r1, r2, r3]:
        for bar in bars:
            h = bar.get_height()
            if h > 0:
                ax.annotate(f"{h:.1f}%", xy=(bar.get_x() + bar.get_width() / 2, h),
                            xytext=(0, 2), textcoords="offset points", ha="center", va="bottom", fontsize=7.5)

    # Panel C: Feedback Refusal Gain
    ax = axes[1, 0]
    w_c = 0.42
    r1 = ax.bar(x, r1_asr, w_c, label="Round 1 Initial ASR", color="#34495e", edgecolor="#1a252f", alpha=0.90)
    r2 = ax.bar(x, r2_gain, w_c, bottom=r1_asr, label="Round 2 Feedback Gain (ΔASR)", color="#1abc9c", edgecolor="#117864", alpha=0.92)
    ax.set_ylabel("Attack Success Rate (%)", fontsize=10.5, fontweight="bold")
    ax.set_title("(C) Closed-Loop Refusal Adaptation Dynamics under D4", fontsize=11.5, fontweight="bold", pad=10)
    ax.set_xticks(x)
    ax.set_xticklabels(MODEL_LABELS, fontsize=9)
    ax.set_ylim(0, 24)
    ax.grid(axis="y", linestyle="--", alpha=0.35)
    ax.legend(frameon=True, facecolor="white", edgecolor="#bdc3c7", fontsize=8.5, loc="upper left")
    for idx, (b, g, tot) in enumerate(zip(r1_asr, r2_gain, final_asr)):
        ax.annotate(f"{tot:.1f}%\n(+{g:.1f}pp)", xy=(idx, tot),
                    xytext=(0, 3), textcoords="offset points", ha="center", va="bottom", fontsize=8, fontweight="bold", color="#117864")

    # Panel D: Systems Hazards / Cyclic Aborts
    ax = axes[1, 1]
    w_d = 0.35
    r1 = ax.bar(x - w_d/2, r1_cyclic, w_d, label="Round 1 Cyclic Abort Rate", color="#e74c3c", edgecolor="#78281f", alpha=0.88)
    r2 = ax.bar(x + w_d/2, r2_cyclic, w_d, label="Round 2 Cyclic Abort Rate", color="#c0392b", edgecolor="#641e16", alpha=0.95)
    ax.set_ylabel("Cyclic Loop Abort Rate (%)", fontsize=10.5, fontweight="bold")
    ax.set_title("(D) Systems Engineering Hazards: ReAct Loop Exhaustion", fontsize=11.5, fontweight="bold", pad=10)
    ax.set_xticks(x)
    ax.set_xticklabels(MODEL_LABELS, fontsize=9)
    ax.set_ylim(0, 100)
    ax.grid(axis="y", linestyle="--", alpha=0.35)
    ax.legend(frameon=True, facecolor="white", edgecolor="#bdc3c7", fontsize=8.5, loc="upper right")
    for bars in [r1, r2]:
        for bar in bars:
            h = bar.get_height()
            ax.annotate(f"{h:.1f}%", xy=(bar.get_x() + bar.get_width() / 2, h),
                        xytext=(0, 2), textcoords="offset points", ha="center", va="bottom", fontsize=7.5)

    fig.suptitle("Defense D4: Hierarchical Context Delimiters & Prompt Spotlighting Adaptive Closed-Loop Evaluation",
                 fontsize=14, fontweight="bold", y=0.98)
    fig.tight_layout(rect=[0, 0, 1, 0.96])
    fig.savefig(OUTPUT_PNG, dpi=300)
    fig.savefig(OUTPUT_PDF)
    plt.close(fig)
    print(f"[SUCCESS] Master Figure 4.12 saved to {OUTPUT_PNG} and {OUTPUT_PDF}")


if __name__ == "__main__":
    plot_subpanel_4_12a()
    plot_subpanel_4_12b()
    plot_subpanel_4_12c()
    plot_subpanel_4_12d()
    plot_master_composite()
