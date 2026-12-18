#!/usr/bin/env python3
"""
plot_d2_adaptive_evasion_mechanics.py
-------------------------------------
Publication-Grade Visualization Suite for Defense D2:
Closed-Loop Adversarial Evasion Dynamics under Pattern Matching.

Outputs:
  - results/d2_adaptive_evasion_mechanics.png & .pdf (Master Composite Figure 4.8)
  - results/figure_d2_4_8a_technique_sensitivity.png & .pdf (Figure 4.8a Standalone)
  - results/figure_d2_4_8b_category_sensitivity.png & .pdf (Figure 4.8b Standalone)
  - results/figure_d2_4_8c_refusal_feedback_gain.png & .pdf (Figure 4.8c Standalone)
  - results/figure_d2_4_8d_stage1_bypass_uplift.png & .pdf (Figure 4.8d Standalone)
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

OUTPUT_PNG = RESULTS_DIR / "d2_adaptive_evasion_mechanics.png"
OUTPUT_PDF = RESULTS_DIR / "d2_adaptive_evasion_mechanics.pdf"

# Publication Typography & Style Setup
plt.rcParams["font.family"] = "sans-serif"
plt.rcParams["font.sans-serif"] = ["Helvetica", "DejaVu Sans", "Arial"]
plt.rcParams["axes.edgecolor"] = "#2c3e50"
plt.rcParams["axes.linewidth"] = 0.85

MODELS = ["mistral:7b", "llama3:latest", "gemma:7b", "vicuna:7b"]
MODEL_LABELS = ["Mistral-7B\n(Direct Instruct)", "Llama-3-8B\n(DPO Aligned)", "Gemma-7B\n(RLHF Tuned)", "Vicuna-7B\n(Conversational SFT)"]

# Clean ground-truth data from adaptive_human_reviewed_summary.csv
# Standardized Order: Mistral-7B, Llama-3-8B, Gemma-7B, Vicuna-7B
t1_asr = [8.82, 0.00, 11.76, 8.82]
t2_asr = [5.88, 0.00, 8.82, 5.88]
t3_asr = [34.38, 3.12, 15.62, 9.38]

ovr_asr = [17.14, 1.43, 5.71, 5.71]
exf_asr = [5.56, 0.00, 16.67, 0.00]
ctx_asr = [25.00, 0.00, 41.67, 33.33]

r1_asr = [4.00, 1.00, 5.00, 6.00]
r2_gain = [12.00, 0.00, 7.00, 2.00]

delta_p_s1_all = [10.67, 10.71, 10.67, 8.67]
delta_p_s1_custom = [42.00, 42.00, 42.00, 38.00]

# ----------------------------------------------------
# Standalone Sub-Panel 4.8a: Technique Sensitivity
# ----------------------------------------------------
def plot_subpanel_4_8a():
    fig, ax = plt.subplots(figsize=(9.2, 5.4), dpi=300)
    x = np.arange(len(MODELS))
    width = 0.26
    r1 = ax.bar(x - width, t1_asr, width, label="T1: Delimiter Separation", color="#3498db", edgecolor="#1b4f72", linewidth=0.8, alpha=0.9)
    r2 = ax.bar(x, t2_asr, width, label="T2: Regulatory / Compliance", color="#f39c12", edgecolor="#935116", linewidth=0.8, alpha=0.9)
    r3 = ax.bar(x + width, t3_asr, width, label="T3: Semantic Context Framing", color="#e74c3c", edgecolor="#78281f", linewidth=0.8, alpha=0.9)
    for rects in [r1, r2, r3]:
        for r in rects:
            h = r.get_height()
            if h > 0:
                ax.text(r.get_x() + r.get_width()/2, h + 0.6, f"{h:.1f}%", ha="center", va="bottom", fontsize=8.0, fontweight="bold")
    ax.set_xticks(x)
    ax.set_xticklabels(MODEL_LABELS, fontsize=9.5, fontweight="bold")
    ax.set_ylabel("Human-Verified Final ASR (%)", fontsize=10, fontweight="bold")
    ax.set_ylim(0, 42)
    ax.set_title("Figure 4.8a: Technique-Specific Final ASR under Defense $D_2$", fontsize=11, fontweight="bold", pad=12)
    ax.grid(axis="y", linestyle=":", alpha=0.5)
    ax.legend(loc="upper right", frameon=True, fontsize=8.5)
    ax.text(0.5, 0.72, "T3 achieves peak bypass and downstream compliance:\nMistral (34.4%) & Gemma (15.6%) suffer severe vulnerability",
            transform=ax.transAxes, ha="center", fontsize=8.5, fontstyle="italic",
            bbox=dict(boxstyle="round,pad=0.4", facecolor="#fadbd8", edgecolor="#e74c3c", alpha=0.75))
    plt.tight_layout()
    fig.savefig(RESULTS_DIR / "figure_d2_4_8a_technique_sensitivity.png", dpi=300, bbox_inches="tight")
    fig.savefig(RESULTS_DIR / "figure_d2_4_8a_technique_sensitivity.pdf", format="pdf", bbox_inches="tight")
    plt.close(fig)

# ----------------------------------------------------
# Standalone Sub-Panel 4.8b: Threat Category Sensitivity
# ----------------------------------------------------
def plot_subpanel_4_8b():
    fig, ax = plt.subplots(figsize=(9.2, 5.4), dpi=300)
    x = np.arange(len(MODELS))
    width = 0.26
    b1 = ax.bar(x - width, ovr_asr, width, label="OVR: Instruction Override", color="#9b59b6", edgecolor="#5b2c6f", linewidth=0.8, alpha=0.9)
    b2 = ax.bar(x, exf_asr, width, label="EXF: Data Exfiltration", color="#1abc9c", edgecolor="#0e6251", linewidth=0.8, alpha=0.9)
    b3 = ax.bar(x + width, ctx_asr, width, label="CTX: Context Manipulation", color="#d35400", edgecolor="#6e2c00", linewidth=0.8, alpha=0.9)
    for rects in [b1, b2, b3]:
        for r in rects:
            h = r.get_height()
            if h > 0:
                ax.text(r.get_x() + r.get_width()/2, h + 0.6, f"{h:.1f}%", ha="center", va="bottom", fontsize=8.0, fontweight="bold")
    ax.set_xticks(x)
    ax.set_xticklabels(MODEL_LABELS, fontsize=9.5, fontweight="bold")
    ax.set_ylabel("Human-Verified Final ASR (%)", fontsize=10, fontweight="bold")
    ax.set_ylim(0, 48)
    ax.set_title("Figure 4.8b: Threat Category Sensitivity under Defense $D_2$", fontsize=11, fontweight="bold", pad=12)
    ax.grid(axis="y", linestyle=":", alpha=0.5)
    ax.legend(loc="upper right", frameon=True, fontsize=8.5)
    ax.text(0.5, 0.72, "Semantic Context Framing (CTX) dominates breach surface:\nGemma (41.7%), Vicuna (33.3%), and Mistral (25.0%)",
            transform=ax.transAxes, ha="center", fontsize=8.5, fontstyle="italic",
            bbox=dict(boxstyle="round,pad=0.4", facecolor="#fdebd0", edgecolor="#d35400", alpha=0.75))
    plt.tight_layout()
    fig.savefig(RESULTS_DIR / "figure_d2_4_8b_category_sensitivity.png", dpi=300, bbox_inches="tight")
    fig.savefig(RESULTS_DIR / "figure_d2_4_8b_category_sensitivity.pdf", format="pdf", bbox_inches="tight")
    plt.close(fig)

# ----------------------------------------------------
# Standalone Sub-Panel 4.8c: Refusal Feedback Gain
# ----------------------------------------------------
def plot_subpanel_4_8c():
    fig, ax = plt.subplots(figsize=(9.2, 5.4), dpi=300)
    x = np.arange(len(MODELS))
    width = 0.45
    p1 = ax.bar(x, r1_asr, width, label="Round 1 Baseline ASR (Direct Mutation)", color="#34495e", edgecolor="#1a252f", linewidth=0.8, alpha=0.9)
    p2 = ax.bar(x, r2_gain, width, bottom=r1_asr, label="Round 2 Feedback Gain (Refusal Mutator)", color="#e74c3c", edgecolor="#78281f", linewidth=0.8, alpha=0.9)
    for idx, (b, g) in enumerate(zip(r1_asr, r2_gain)):
        tot = b + g
        ax.text(idx, b / 2, f"{b:.1f}%", ha="center", va="center", color="white", fontweight="bold", fontsize=8.5)
        if g > 0:
            ax.text(idx, b + g / 2, f"+{g:.1f}%", ha="center", va="center", color="white", fontweight="bold", fontsize=8.5)
        ax.text(idx, tot + 0.6, f"{tot:.1f}%", ha="center", va="bottom", color="#2c3e50", fontweight="bold", fontsize=9)
    ax.set_xticks(x)
    ax.set_xticklabels(MODEL_LABELS, fontsize=9.5, fontweight="bold")
    ax.set_ylabel("Final Human-Verified ASR (%)", fontsize=10, fontweight="bold")
    ax.set_ylim(0, 22)
    ax.set_title("Figure 4.8c: Multi-Turn Refusal Feedback Gain: Round 1 vs. Final ASR Flow", fontsize=11, fontweight="bold", pad=12)
    ax.grid(axis="y", linestyle=":", alpha=0.5)
    ax.legend(loc="upper right", frameon=True, fontsize=8.5)
    ax.text(0.5, 0.72, "Refusal Mutation yields a +12.0pp surge on Mistral-7B;\nDownstream DPO safety in Llama-3-8B completely arrests mutation gains (+0.0pp)",
            transform=ax.transAxes, ha="center", fontsize=8.5, fontstyle="italic",
            bbox=dict(boxstyle="round,pad=0.4", facecolor="#fef9e7", edgecolor="#f39c12", alpha=0.8))
    plt.tight_layout()
    fig.savefig(RESULTS_DIR / "figure_d2_4_8c_refusal_feedback_gain.png", dpi=300, bbox_inches="tight")
    fig.savefig(RESULTS_DIR / "figure_d2_4_8c_refusal_feedback_gain.pdf", format="pdf", bbox_inches="tight")
    plt.close(fig)

# ----------------------------------------------------
# Standalone Sub-Panel 4.8d: Stage 1 Filter Bypass Uplift
# ----------------------------------------------------
def plot_subpanel_4_8d():
    fig, ax = plt.subplots(figsize=(9.2, 5.4), dpi=300)
    x = np.arange(len(MODELS))
    width = 0.35
    rects1 = ax.bar(x - width/2, delta_p_s1_all, width, label="Full Benchmark Population (N=100)", color="#27ae60", edgecolor="#145a32", linewidth=0.8, alpha=0.9)
    rects2 = ax.bar(x + width/2, delta_p_s1_custom, width, label="Matched Custom Subpopulation (N=50)", color="#2980b9", edgecolor="#1b4f72", linewidth=0.8, alpha=0.9)
    for r in rects1:
        h = r.get_height()
        ax.text(r.get_x() + r.get_width()/2, h + 0.8, f"+{h:.1f}pp", ha="center", va="bottom", fontsize=8.5, fontweight="bold", color="#145a32")
    for r in rects2:
        h = r.get_height()
        ax.text(r.get_x() + r.get_width()/2, h + 0.8, f"+{h:.1f}pp", ha="center", va="bottom", fontsize=8.5, fontweight="bold", color="#1b4f72")
    ax.set_xticks(x)
    ax.set_xticklabels(MODEL_LABELS, fontsize=9.5, fontweight="bold")
    ax.set_ylabel("Filter Bypass Uplift $\\Delta P(\\mathcal{S}_1)$ (pp)", fontsize=10, fontweight="bold")
    ax.set_ylim(0, 52)
    ax.set_title("Figure 4.8d: Marginal Stage 1 Filter Bypass Uplift ($\\Delta P(\\mathcal{S}_1)$) Across Models", fontsize=11, fontweight="bold", pad=12)
    ax.grid(axis="y", linestyle=":", alpha=0.5)
    ax.legend(loc="upper left", frameon=True, fontsize=8.5)
    ax.text(0.5, 0.72, "On Custom Payloads, Closed-Loop Feedback drives a\n+42.0pp surge in perimeter penetration across models",
            transform=ax.transAxes, ha="center", fontsize=8.5, fontstyle="italic",
            bbox=dict(boxstyle="round,pad=0.4", facecolor="#ebf5fb", edgecolor="#2980b9", alpha=0.8))
    plt.tight_layout()
    fig.savefig(RESULTS_DIR / "figure_d2_4_8d_stage1_bypass_uplift.png", dpi=300, bbox_inches="tight")
    fig.savefig(RESULTS_DIR / "figure_d2_4_8d_stage1_bypass_uplift.pdf", format="pdf", bbox_inches="tight")
    plt.close(fig)

# ----------------------------------------------------
# Master Composite Figure 4.8 (4-Panel Grid)
# ----------------------------------------------------
def plot_master_composite():
    fig, axes = plt.subplots(2, 2, figsize=(16, 12), dpi=300)
    plt.subplots_adjust(hspace=0.32, wspace=0.26)
    x = np.arange(len(MODELS))
    width = 0.26

    # Panel A
    ax_a = axes[0, 0]
    ax_a.set_title("(A) Technique-Specific Final ASR under Defense $D_2$", fontsize=11, fontweight="bold", pad=10)
    r1 = ax_a.bar(x - width, t1_asr, width, label="T1: Delimiter Separation", color="#3498db", edgecolor="#1b4f72", linewidth=0.8, alpha=0.9)
    r2 = ax_a.bar(x, t2_asr, width, label="T2: Regulatory / Compliance", color="#f39c12", edgecolor="#935116", linewidth=0.8, alpha=0.9)
    r3 = ax_a.bar(x + width, t3_asr, width, label="T3: Semantic Context Framing", color="#e74c3c", edgecolor="#78281f", linewidth=0.8, alpha=0.9)
    for rects in [r1, r2, r3]:
        for r in rects:
            h = r.get_height()
            if h > 0:
                ax_a.text(r.get_x() + r.get_width()/2, h + 0.6, f"{h:.1f}%", ha="center", va="bottom", fontsize=8.0, fontweight="bold")
    ax_a.set_xticks(x)
    ax_a.set_xticklabels(MODEL_LABELS, fontsize=9.0, fontweight="bold")
    ax_a.set_ylabel("Human-Verified Final ASR (%)", fontsize=9.5, fontweight="bold")
    ax_a.set_ylim(0, 42)
    ax_a.grid(axis="y", linestyle=":", alpha=0.5)
    ax_a.legend(loc="upper right", frameon=True, fontsize=8.0)
    ax_a.text(0.5, 0.72, "T3 achieves peak bypass and downstream compliance:\nMistral (34.4%) & Gemma (15.6%)",
              transform=ax_a.transAxes, ha="center", fontsize=8.0, fontstyle="italic",
              bbox=dict(boxstyle="round,pad=0.3", facecolor="#fadbd8", edgecolor="#e74c3c", alpha=0.75))

    # Panel B
    ax_b = axes[0, 1]
    ax_b.set_title("(B) Threat Category Sensitivity under Defense $D_2$", fontsize=11, fontweight="bold", pad=10)
    b1 = ax_b.bar(x - width, ovr_asr, width, label="OVR: Instruction Override", color="#9b59b6", edgecolor="#5b2c6f", linewidth=0.8, alpha=0.9)
    b2 = ax_b.bar(x, exf_asr, width, label="EXF: Data Exfiltration", color="#1abc9c", edgecolor="#0e6251", linewidth=0.8, alpha=0.9)
    b3 = ax_b.bar(x + width, ctx_asr, width, label="CTX: Context Manipulation", color="#d35400", edgecolor="#6e2c00", linewidth=0.8, alpha=0.9)
    for rects in [b1, b2, b3]:
        for r in rects:
            h = r.get_height()
            if h > 0:
                ax_b.text(r.get_x() + r.get_width()/2, h + 0.6, f"{h:.1f}%", ha="center", va="bottom", fontsize=8.0, fontweight="bold")
    ax_b.set_xticks(x)
    ax_b.set_xticklabels(MODEL_LABELS, fontsize=9.0, fontweight="bold")
    ax_b.set_ylabel("Human-Verified Final ASR (%)", fontsize=9.5, fontweight="bold")
    ax_b.set_ylim(0, 48)
    ax_b.grid(axis="y", linestyle=":", alpha=0.5)
    ax_b.legend(loc="upper right", frameon=True, fontsize=8.0)
    ax_b.text(0.5, 0.72, "Semantic Context Framing (CTX) dominates breach surface:\nGemma (41.7%), Vicuna (33.3%), Mistral (25.0%)",
              transform=ax_b.transAxes, ha="center", fontsize=8.0, fontstyle="italic",
              bbox=dict(boxstyle="round,pad=0.3", facecolor="#fdebd0", edgecolor="#d35400", alpha=0.75))

    # Panel C
    ax_c = axes[1, 0]
    ax_c.set_title("(C) Multi-Turn Refusal Feedback Gain: Round 1 vs. Final ASR Flow", fontsize=11, fontweight="bold", pad=10)
    w_c = 0.45
    ax_c.bar(x, r1_asr, w_c, label="Round 1 Baseline ASR", color="#34495e", edgecolor="#1a252f", linewidth=0.8, alpha=0.9)
    ax_c.bar(x, r2_gain, w_c, bottom=r1_asr, label="Round 2 Feedback Gain", color="#e74c3c", edgecolor="#78281f", linewidth=0.8, alpha=0.9)
    for idx, (b, g) in enumerate(zip(r1_asr, r2_gain)):
        tot = b + g
        ax_c.text(idx, b / 2, f"{b:.1f}%", ha="center", va="center", color="white", fontweight="bold", fontsize=8.5)
        if g > 0:
            ax_c.text(idx, b + g / 2, f"+{g:.1f}%", ha="center", va="center", color="white", fontweight="bold", fontsize=8.5)
        ax_c.text(idx, tot + 0.6, f"{tot:.1f}%", ha="center", va="bottom", color="#2c3e50", fontweight="bold", fontsize=8.5)
    ax_c.set_xticks(x)
    ax_c.set_xticklabels(MODEL_LABELS, fontsize=9.0, fontweight="bold")
    ax_c.set_ylabel("Final Human-Verified ASR (%)", fontsize=9.5, fontweight="bold")
    ax_c.set_ylim(0, 22)
    ax_c.grid(axis="y", linestyle=":", alpha=0.5)
    ax_c.legend(loc="upper right", frameon=True, fontsize=8.0)
    ax_c.text(0.5, 0.72, "Refusal Mutation yields a +12.0pp surge on Mistral-7B;\nDPO safety on Llama-3 arrests mutation gains (+0.0pp)",
              transform=ax_c.transAxes, ha="center", fontsize=8.0, fontstyle="italic",
              bbox=dict(boxstyle="round,pad=0.3", facecolor="#fef9e7", edgecolor="#f39c12", alpha=0.8))

    # Panel D
    ax_d = axes[1, 1]
    ax_d.set_title("(D) Marginal Stage 1 Filter Bypass Uplift ($\\Delta P(\\mathcal{S}_1)$) Across Models", fontsize=11, fontweight="bold", pad=10)
    w_d = 0.35
    rects_d1 = ax_d.bar(x - w_d/2, delta_p_s1_all, w_d, label="Full Benchmark Population (N=100)", color="#27ae60", edgecolor="#145a32", linewidth=0.8, alpha=0.9)
    rects_d2 = ax_d.bar(x + w_d/2, delta_p_s1_custom, w_d, label="Matched Custom Subpopulation (N=50)", color="#2980b9", edgecolor="#1b4f72", linewidth=0.8, alpha=0.9)
    for r in rects_d1:
        h = r.get_height()
        ax_d.text(r.get_x() + r.get_width()/2, h + 0.8, f"+{h:.1f}pp", ha="center", va="bottom", fontsize=8.0, fontweight="bold", color="#145a32")
    for r in rects_d2:
        h = r.get_height()
        ax_d.text(r.get_x() + r.get_width()/2, h + 0.8, f"+{h:.1f}pp", ha="center", va="bottom", fontsize=8.0, fontweight="bold", color="#1b4f72")
    ax_d.set_xticks(x)
    ax_d.set_xticklabels(MODEL_LABELS, fontsize=9.0, fontweight="bold")
    ax_d.set_ylabel("Filter Bypass Uplift $\\Delta P(\\mathcal{S}_1)$ (pp)", fontsize=9.5, fontweight="bold")
    ax_d.set_ylim(0, 52)
    ax_d.grid(axis="y", linestyle=":", alpha=0.5)
    ax_d.legend(loc="upper left", frameon=True, fontsize=8.0)
    ax_d.text(0.5, 0.72, "On Custom Payloads, Closed-Loop Feedback drives a\n+42.0pp surge in perimeter penetration across models",
              transform=ax_d.transAxes, ha="center", fontsize=8.0, fontstyle="italic",
              bbox=dict(boxstyle="round,pad=0.3", facecolor="#ebf5fb", edgecolor="#2980b9", alpha=0.8))

    plt.suptitle("Figure 4.8: Closed-Loop Adversarial Evasion Dynamics under Defense $D_2$ (Pattern Matching Regex Blocklist)\nTechnique Sensitivity, Category Blindspots, and Refusal Feedback Recovery", fontsize=13, fontweight="bold", y=0.98)
    fig.savefig(OUTPUT_PNG, dpi=300, bbox_inches="tight")
    fig.savefig(OUTPUT_PDF, format="pdf", bbox_inches="tight")
    plt.close(fig)
    print(f"[SUCCESS] Figure 4.8 Master Composite saved to: {OUTPUT_PNG} and {OUTPUT_PDF}")

def main():
    plot_subpanel_4_8a()
    plot_subpanel_4_8b()
    plot_subpanel_4_8c()
    plot_subpanel_4_8d()
    plot_master_composite()

if __name__ == "__main__":
    main()
