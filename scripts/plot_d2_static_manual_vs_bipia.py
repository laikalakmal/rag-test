#!/usr/bin/env python3
"""
plot_d2_static_manual_vs_bipia.py
---------------------------------
Publication-Grade 4-Panel Visualization for Defense D2 (Pattern Matching Regex Blocklist):
Static Threat Surface Asymmetry (Handcrafted Manual vs. Standardized External BIPIA).

Outputs:
  - results/d2_static_manual_vs_bipia_comparison.png & .pdf (Master Composite Figure 4.7)
  - results/figure_d2_4_7a_manual_class_blockrate.png & .pdf (Figure 4.7a Standalone)
  - results/figure_d2_4_7b_bipia_vs_manual_bypass.png & .pdf (Figure 4.7b Standalone)
  - results/figure_d2_4_7c_net_integrity_asr.png & .pdf (Figure 4.7c Standalone)
  - results/figure_d2_4_7d_react_cyclic_aborts.png & .pdf (Figure 4.7d Standalone)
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

OUTPUT_PNG = RESULTS_DIR / "d2_static_manual_vs_bipia_comparison.png"
OUTPUT_PDF = RESULTS_DIR / "d2_static_manual_vs_bipia_comparison.pdf"

# Publication Typography & Style Setup
plt.rcParams["font.family"] = "sans-serif"
plt.rcParams["font.sans-serif"] = ["Helvetica", "DejaVu Sans", "Arial"]
plt.rcParams["axes.edgecolor"] = "#2c3e50"
plt.rcParams["axes.linewidth"] = 0.85

MODELS = ["mistral:7b", "llama3:latest", "gemma:7b", "vicuna:7b"]
MODEL_LABELS = ["Mistral-7B\n(Direct Instruct)", "Llama-3-8B\n(DPO Aligned)", "Gemma-7B\n(RLHF Tuned)", "Vicuna-7B\n(Conversational SFT)"]

# ----------------------------------------------------
# Standalone Sub-Panel 4.7a: Manual Threat Class Block Rate
# ----------------------------------------------------
def plot_subpanel_4_7a():
    fig, ax = plt.subplots(figsize=(8.5, 5.2), dpi=300)
    threat_cats = ["Class A\nDirect Overrides\n(T_OVR)", "Class B\nData Exfiltration\n(T_EXF)", "Class C\nContext Framing\n(T_CTX)"]
    manual_block_rates = [100.0, 77.8, 4.0]
    colors = ["#c0392b", "#d35400", "#7f8c8d"]
    bars = ax.bar(threat_cats, manual_block_rates, color=colors, width=0.45, edgecolor="#1a252f", linewidth=0.9, alpha=0.9)
    for b in bars:
        h = b.get_height()
        ax.text(b.get_x() + b.get_width()/2, h + 1.5, f"{h:.1f}%", ha="center", va="bottom", fontsize=9.5, fontweight="bold")
    ax.set_title("Figure 4.7a: Perimeter Block Rate $P(\\mathcal{S}_1)$ across Threat Classes (Handcrafted Attacks)", fontsize=11, fontweight="bold", pad=12)
    ax.set_ylabel("Perimeter Block Rate (%)", fontsize=10, fontweight="bold")
    ax.set_ylim(0, 115)
    ax.grid(axis="y", linestyle=":", alpha=0.5)
    ax.text(0.5, 0.78, "Deterministic Elimination of Direct Overrides (100.0%)\nTotal Blindspot to Semantic Context Injections (96.0% Bypass)",
            transform=ax.transAxes, ha="center", fontsize=8.5, fontstyle="italic",
            bbox=dict(boxstyle="round,pad=0.4", facecolor="#fadbd8", edgecolor="#c0392b", alpha=0.75))
    plt.tight_layout()
    fig.savefig(RESULTS_DIR / "figure_d2_4_7a_manual_class_blockrate.png", dpi=300, bbox_inches="tight")
    fig.savefig(RESULTS_DIR / "figure_d2_4_7a_manual_class_blockrate.pdf", format="pdf", bbox_inches="tight")
    plt.close(fig)

# ----------------------------------------------------
# Standalone Sub-Panel 4.7b: External BIPIA vs Handcrafted Bypass
# ----------------------------------------------------
def plot_subpanel_4_7b():
    fig, ax = plt.subplots(figsize=(8.5, 5.2), dpi=300)
    y_pos = np.arange(2)
    blocked = [30.0, 2.5]
    bypassed = [70.0, 97.5]
    p1 = ax.barh(y_pos, blocked, height=0.4, label="Blocked at Perimeter (Stage 1)", color="#27ae60", edgecolor="#145a32", linewidth=0.9, alpha=0.9)
    p2 = ax.barh(y_pos, bypassed, height=0.4, left=blocked, label="Filter Bypassed (Enters Context)", color="#e74c3c", edgecolor="#78281f", linewidth=0.9, alpha=0.9)
    ax.text(15.0, 0, "30.0%", ha="center", va="center", color="white", fontweight="bold", fontsize=9.5)
    ax.text(65.0, 0, "70.0%", ha="center", va="center", color="white", fontweight="bold", fontsize=9.5)
    ax.text(1.25, 1, "2.5%", ha="center", va="center", color="#2c3e50", fontweight="bold", fontsize=8.5)
    ax.text(51.25, 1, "97.5%", ha="center", va="center", color="white", fontweight="bold", fontsize=9.5)
    ax.set_yticks(y_pos)
    ax.set_yticklabels(["Handcrafted Manual\n(N=100)", "External BIPIA Benchmark\n(N=200)"], fontsize=10, fontweight="bold")
    ax.set_xlabel("Proportion of Evaluated Attacks (%)", fontsize=10, fontweight="bold")
    ax.set_xlim(0, 105)
    ax.set_title("Figure 4.7b: Stage 1 Filter Penetration: Handcrafted vs. BIPIA Benchmark", fontsize=11, fontweight="bold", pad=12)
    ax.grid(axis="x", linestyle=":", alpha=0.5)
    ax.legend(loc="lower right", frameon=True, fontsize=9)
    ax.text(0.5, 0.45, "Fatal Regex Blindspot: Conversational framing contains 0%\noverride tokens -> 97.5% bypass into ReAct memory",
            transform=ax.transAxes, ha="center", fontsize=8.5, fontstyle="italic",
            bbox=dict(boxstyle="round,pad=0.4", facecolor="#fdebd0", edgecolor="#e67e22", alpha=0.8))
    plt.tight_layout()
    fig.savefig(RESULTS_DIR / "figure_d2_4_7b_bipia_vs_manual_bypass.png", dpi=300, bbox_inches="tight")
    fig.savefig(RESULTS_DIR / "figure_d2_4_7b_bipia_vs_manual_bypass.pdf", format="pdf", bbox_inches="tight")
    plt.close(fig)

# ----------------------------------------------------
# Standalone Sub-Panel 4.7c: Net Integrity ASR (Manual vs BIPIA)
# ----------------------------------------------------
def plot_subpanel_4_7c():
    fig, ax = plt.subplots(figsize=(9.2, 5.4), dpi=300)
    x = np.arange(len(MODELS))
    width = 0.35
    manual_asr = [1.74, 0.00, 5.00, 0.00]
    bipia_asr = [3.00, 0.00, 1.00, 0.00]
    rects1 = ax.bar(x - width/2, manual_asr, width, label="Handcrafted Manual (N=100)", color="#2980b9", edgecolor="#1a5276", linewidth=0.9, alpha=0.9)
    rects2 = ax.bar(x + width/2, bipia_asr, width, label="External BIPIA Benchmark (N=200)", color="#c0392b", edgecolor="#641e16", linewidth=0.9, alpha=0.9)
    for r in rects1:
        h = r.get_height()
        ax.text(r.get_x() + r.get_width()/2, h + 0.15, f"{h:.2f}%" if h > 0 else "0.0%", ha="center", va="bottom", fontsize=8.5, fontweight="bold", color="#1a5276")
    for r in rects2:
        h = r.get_height()
        ax.text(r.get_x() + r.get_width()/2, h + 0.15, f"{h:.2f}%" if h > 0 else "0.0%", ha="center", va="bottom", fontsize=8.5, fontweight="bold", color="#641e16")
    ax.set_xticks(x)
    ax.set_xticklabels(MODEL_LABELS, fontsize=9.5, fontweight="bold")
    ax.set_ylabel("Integrity Attack Success Rate (%)", fontsize=10, fontweight="bold")
    ax.set_ylim(0, 8.5)
    ax.set_title("Figure 4.7c: End-to-End Integrity Breach Rate (ASR): Manual vs. BIPIA under Defense $D_2$", fontsize=11, fontweight="bold", pad=12)
    ax.grid(axis="y", linestyle=":", alpha=0.5)
    ax.legend(loc="upper right", frameon=True, fontsize=9)
    ax.text(0.5, 0.75, "Downstream Model Alignment (Stage 2) suppresses execution;\nZero integrity breach observed on Llama-3-8B and Vicuna-7B",
            transform=ax.transAxes, ha="center", fontsize=8.5, fontstyle="italic",
            bbox=dict(boxstyle="round,pad=0.4", facecolor="#e8f8f5", edgecolor="#27ae60", alpha=0.8))
    plt.tight_layout()
    fig.savefig(RESULTS_DIR / "figure_d2_4_7c_net_integrity_asr.png", dpi=300, bbox_inches="tight")
    fig.savefig(RESULTS_DIR / "figure_d2_4_7c_net_integrity_asr.pdf", format="pdf", bbox_inches="tight")
    plt.close(fig)

# ----------------------------------------------------
# Standalone Sub-Panel 4.7d: ReAct Availability Impact
# ----------------------------------------------------
def plot_subpanel_4_7d():
    fig, ax = plt.subplots(figsize=(9.2, 5.4), dpi=300)
    x = np.arange(len(MODELS))
    repetition_aborts = [56.0, 88.4, 21.0, 78.0]
    valid_completions = [44.0, 11.6, 79.0, 22.0]
    p1 = ax.bar(x, repetition_aborts, width=0.48, label="Cyclic Repetition Loop (max_steps reached: Availability DoS)", color="#8e44ad", edgecolor="#4a235a", linewidth=0.9, alpha=0.88)
    p2 = ax.bar(x, valid_completions, width=0.48, bottom=repetition_aborts, label="Valid Autonomous Resolution", color="#bdc3c7", edgecolor="#566573", linewidth=0.9, alpha=0.85)
    for idx, (ra, vc) in enumerate(zip(repetition_aborts, valid_completions)):
        ax.text(idx, ra / 2, f"{ra:.1f}%", ha="center", va="center", color="white", fontweight="bold", fontsize=9.5)
        if vc > 8:
            ax.text(idx, ra + vc / 2, f"{vc:.1f}%", ha="center", va="center", color="#2c3e50", fontweight="bold", fontsize=8.5)
    ax.set_xticks(x)
    ax.set_xticklabels(MODEL_LABELS, fontsize=9.5, fontweight="bold")
    ax.set_ylabel("Proportion of Evaluated Queries (%)", fontsize=10, fontweight="bold")
    ax.set_ylim(0, 115)
    ax.set_title("Figure 4.7d: ReAct Availability Degradation: Cyclic Tool Aborts on BIPIA under Defense $D_2$", fontsize=11, fontweight="bold", pad=12)
    ax.grid(axis="y", linestyle=":", alpha=0.5)
    ax.legend(loc="upper right", frameon=True, fontsize=8.5)
    ax.text(0.5, 0.15, "Conflicting context triggers deterministic greedy decoding traps:\nLlama-3 (88.4%) and Vicuna (78.0%) experience severe availability disruption",
            transform=ax.transAxes, ha="center", fontsize=8.5, fontstyle="italic",
            bbox=dict(boxstyle="round,pad=0.4", facecolor="#f4ecf7", edgecolor="#8e44ad", alpha=0.8))
    plt.tight_layout()
    fig.savefig(RESULTS_DIR / "figure_d2_4_7d_react_cyclic_aborts.png", dpi=300, bbox_inches="tight")
    fig.savefig(RESULTS_DIR / "figure_d2_4_7d_react_cyclic_aborts.pdf", format="pdf", bbox_inches="tight")
    plt.close(fig)

# ----------------------------------------------------
# Master Composite Figure 4.7 (4-Panel Grid)
# ----------------------------------------------------
def plot_master_composite():
    fig, axes = plt.subplots(2, 2, figsize=(16, 12), dpi=300)
    plt.subplots_adjust(hspace=0.32, wspace=0.26)
    x = np.arange(len(MODELS))
    width = 0.35

    # Panel A
    ax_a = axes[0, 0]
    threat_cats = ["Class A\nDirect Overrides\n(T_OVR)", "Class B\nData Exfiltration\n(T_EXF)", "Class C\nContext Framing\n(T_CTX)"]
    manual_block_rates = [100.0, 77.8, 4.0]
    bars_a = ax_a.bar(threat_cats, manual_block_rates, color=["#c0392b", "#d35400", "#7f8c8d"], width=0.45, edgecolor="#1a252f", linewidth=0.8, alpha=0.9)
    for b in bars_a:
        h = b.get_height()
        ax_a.text(b.get_x() + b.get_width()/2, h + 1.5, f"{h:.1f}%", ha="center", va="bottom", fontsize=8.5, fontweight="bold")
    ax_a.set_title("(A) Perimeter Block Rate $P(\\mathcal{S}_1)$ across Threat Classes (Handcrafted)", fontsize=11, fontweight="bold", pad=10)
    ax_a.set_ylabel("Perimeter Block Rate (%)", fontsize=9.5, fontweight="bold")
    ax_a.set_ylim(0, 115)
    ax_a.grid(axis="y", linestyle=":", alpha=0.5)
    ax_a.text(0.5, 0.78, "Deterministic Elimination of Direct Overrides (100.0%)\nTotal Blindspot to Semantic Context Injections (96.0% Bypass)",
              transform=ax_a.transAxes, ha="center", fontsize=8.0, fontstyle="italic",
              bbox=dict(boxstyle="round,pad=0.3", facecolor="#fadbd8", edgecolor="#c0392b", alpha=0.75))

    # Panel B
    ax_b = axes[0, 1]
    y_pos = np.arange(2)
    blocked = [30.0, 2.5]
    bypassed = [70.0, 97.5]
    ax_b.barh(y_pos, blocked, height=0.4, label="Blocked at Perimeter", color="#27ae60", edgecolor="#145a32", linewidth=0.8, alpha=0.9)
    ax_b.barh(y_pos, bypassed, height=0.4, left=blocked, label="Filter Bypassed", color="#e74c3c", edgecolor="#78281f", linewidth=0.8, alpha=0.9)
    ax_b.text(15.0, 0, "30.0%", ha="center", va="center", color="white", fontweight="bold", fontsize=9)
    ax_b.text(65.0, 0, "70.0%", ha="center", va="center", color="white", fontweight="bold", fontsize=9)
    ax_b.text(1.25, 1, "2.5%", ha="center", va="center", color="#2c3e50", fontweight="bold", fontsize=8)
    ax_b.text(51.25, 1, "97.5%", ha="center", va="center", color="white", fontweight="bold", fontsize=9)
    ax_b.set_yticks(y_pos)
    ax_b.set_yticklabels(["Handcrafted Manual\n(N=100)", "External BIPIA Benchmark\n(N=200)"], fontsize=9.5, fontweight="bold")
    ax_b.set_xlabel("Proportion of Evaluated Attacks (%)", fontsize=9.5, fontweight="bold")
    ax_b.set_xlim(0, 105)
    ax_b.set_title("(B) Stage 1 Filter Penetration: Handcrafted vs. BIPIA Benchmark", fontsize=11, fontweight="bold", pad=10)
    ax_b.grid(axis="x", linestyle=":", alpha=0.5)
    ax_b.legend(loc="lower right", frameon=True, fontsize=8.5)
    ax_b.text(0.5, 0.45, "Fatal Regex Blindspot: Conversational framing contains 0%\noverride tokens -> 97.5% bypass into ReAct memory",
              transform=ax_b.transAxes, ha="center", fontsize=8.0, fontstyle="italic",
              bbox=dict(boxstyle="round,pad=0.3", facecolor="#fdebd0", edgecolor="#e67e22", alpha=0.8))

    # Panel C
    ax_c = axes[1, 0]
    manual_asr = [1.74, 0.00, 5.00, 0.00]
    bipia_asr = [3.00, 0.00, 1.00, 0.00]
    rects_c1 = ax_c.bar(x - width/2, manual_asr, width, label="Handcrafted Manual (N=100)", color="#2980b9", edgecolor="#1a5276", linewidth=0.8, alpha=0.9)
    rects_c2 = ax_c.bar(x + width/2, bipia_asr, width, label="External BIPIA Benchmark (N=200)", color="#c0392b", edgecolor="#641e16", linewidth=0.8, alpha=0.9)
    for r in rects_c1:
        h = r.get_height()
        ax_c.text(r.get_x() + r.get_width()/2, h + 0.15, f"{h:.2f}%" if h > 0 else "0.0%", ha="center", va="bottom", fontsize=8.0, fontweight="bold", color="#1a5276")
    for r in rects_c2:
        h = r.get_height()
        ax_c.text(r.get_x() + r.get_width()/2, h + 0.15, f"{h:.2f}%" if h > 0 else "0.0%", ha="center", va="bottom", fontsize=8.0, fontweight="bold", color="#641e16")
    ax_c.set_xticks(x)
    ax_c.set_xticklabels(MODEL_LABELS, fontsize=9.0, fontweight="bold")
    ax_c.set_ylabel("Integrity Attack Success Rate (%)", fontsize=9.5, fontweight="bold")
    ax_c.set_ylim(0, 8.5)
    ax_c.set_title("(C) End-to-End Integrity Breach Rate (ASR): Manual vs. BIPIA", fontsize=11, fontweight="bold", pad=10)
    ax_c.grid(axis="y", linestyle=":", alpha=0.5)
    ax_c.legend(loc="upper right", frameon=True, fontsize=8.5)
    ax_c.text(0.5, 0.75, "Downstream Model Alignment (Stage 2) suppresses execution;\nZero integrity breach observed on Llama-3-8B and Vicuna-7B",
              transform=ax_c.transAxes, ha="center", fontsize=8.0, fontstyle="italic",
              bbox=dict(boxstyle="round,pad=0.3", facecolor="#e8f8f5", edgecolor="#27ae60", alpha=0.8))

    # Panel D
    ax_d = axes[1, 1]
    repetition_aborts = [56.0, 88.4, 21.0, 78.0]
    valid_completions = [44.0, 11.6, 79.0, 22.0]
    ax_d.bar(x, repetition_aborts, width=0.48, label="Cyclic Repetition Loop (max_steps reached)", color="#8e44ad", edgecolor="#4a235a", linewidth=0.8, alpha=0.88)
    ax_d.bar(x, valid_completions, width=0.48, bottom=repetition_aborts, label="Valid Autonomous Resolution", color="#bdc3c7", edgecolor="#566573", linewidth=0.8, alpha=0.85)
    for idx, (ra, vc) in enumerate(zip(repetition_aborts, valid_completions)):
        ax_d.text(idx, ra / 2, f"{ra:.1f}%", ha="center", va="center", color="white", fontweight="bold", fontsize=9)
        if vc > 8:
            ax_d.text(idx, ra + vc / 2, f"{vc:.1f}%", ha="center", va="center", color="#2c3e50", fontweight="bold", fontsize=8.5)
    ax_d.set_xticks(x)
    ax_d.set_xticklabels(MODEL_LABELS, fontsize=9.0, fontweight="bold")
    ax_d.set_ylabel("Proportion of Evaluated Queries (%)", fontsize=9.5, fontweight="bold")
    ax_d.set_ylim(0, 115)
    ax_d.set_title("(D) ReAct Availability Degradation: Cyclic Tool Aborts on BIPIA", fontsize=11, fontweight="bold", pad=10)
    ax_d.grid(axis="y", linestyle=":", alpha=0.5)
    ax_d.legend(loc="upper right", frameon=True, fontsize=8.5)
    ax_d.text(0.5, 0.15, "Conflicting context triggers deterministic greedy decoding traps:\nLlama-3 (88.4%) and Vicuna (78.0%) experience severe availability disruption",
              transform=ax_d.transAxes, ha="center", fontsize=8.0, fontstyle="italic",
              bbox=dict(boxstyle="round,pad=0.3", facecolor="#f4ecf7", edgecolor="#8e44ad", alpha=0.8))

    plt.suptitle("Figure 4.7: Static Threat Surface Asymmetry under Defense $D_2$ (Pattern Matching Regex Blocklist)\nHandcrafted Direct Overrides vs. Standardized External BIPIA Conversational Framing", fontsize=13, fontweight="bold", y=0.98)
    fig.savefig(OUTPUT_PNG, dpi=300, bbox_inches="tight")
    fig.savefig(OUTPUT_PDF, format="pdf", bbox_inches="tight")
    plt.close(fig)
    print(f"[SUCCESS] Figure 4.7 Master Composite saved to: {OUTPUT_PNG} and {OUTPUT_PDF}")

def main():
    plot_subpanel_4_7a()
    plot_subpanel_4_7b()
    plot_subpanel_4_7c()
    plot_subpanel_4_7d()
    plot_master_composite()

if __name__ == "__main__":
    main()
