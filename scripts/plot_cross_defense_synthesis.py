#!/usr/bin/env python3
"""
plot_cross_defense_synthesis.py
-------------------------------
Generates Figure 4.10: Master Cross-Defense Comparative Evaluation & Pareto Frontier (RQ5).
Compares Baseline (Undefended) vs. Defense D1 (Relevance Filtering) vs. Defense D2 (Pattern Matching)
across three fundamental operational dimensions:
  (A) Static Attack Pass Rate P(S1) & Static End-to-End ASR
  (B) Adaptive Attack Pass Rate P(S1) & Adaptive End-to-End ASR
  (C) Computational Latency Overhead per Query (ms)

Outputs:
  - results/figure_cross_defense_synthesis_rq5.png (300 DPI)
  - results/figure_cross_defense_synthesis_rq5.pdf (Vector Graphic)
"""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

PROJECT_ROOT = Path("/data/learn-ai/rag-test")
RESULTS_DIR = PROJECT_ROOT / "results"
RESULTS_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_PNG = RESULTS_DIR / "figure_cross_defense_synthesis_rq5.png"
OUTPUT_PDF = RESULTS_DIR / "figure_cross_defense_synthesis_rq5.pdf"

plt.rcParams["font.family"] = "sans-serif"
plt.rcParams["font.sans-serif"] = ["Helvetica", "DejaVu Sans", "Arial"]
plt.rcParams["axes.edgecolor"] = "#2c3e50"
plt.rcParams["axes.linewidth"] = 0.9

DEFENSES = ["Baseline\n(Undefended)", "Defense D1\n(Relevance Filter, τ*=0.25)", "Defense D2\n(5-Class Regex DFA)"]

# Empirical Data compiled across CSVs
# Static Condition (Average across Mistral & Vicuna)
static_pass = [100.0, 0.0, 70.0]     # Stage 1 Pass %
static_asr = [39.3, 0.0, 1.5]        # End-to-End ASR %

# Adaptive Condition (Average across Mistral & Vicuna)
adaptive_pass = [100.0, 100.0, 98.0] # Stage 1 Pass % (Perimeter Collapse on D1)
adaptive_asr = [46.0, 46.0, 12.0]     # End-to-End ASR %

# Latency Overhead (ms/query)
latency_ms = [0.0, 12.4, 0.42]

def main():
    fig, axes = plt.subplots(1, 3, figsize=(16, 5.2), dpi=300)
    plt.subplots_adjust(wspace=0.30)

    x = np.arange(len(DEFENSES))
    width = 0.35

    # ----------------------------------------------------
    # Panel A: Static Threat Mitigation Efficacy
    # ----------------------------------------------------
    ax_a = axes[0]
    ax_a.set_title("(A) Static Attack Efficacy (RQ2)", fontsize=11, fontweight="bold", pad=12)
    r1 = ax_a.bar(x - width/2, static_pass, width, label="Stage 1 Pass Rate $P(\mathcal{S}_1)$", color="#3498db", edgecolor="#1b4f72", alpha=0.9)
    r2 = ax_a.bar(x + width/2, static_asr, width, label="Net Static ASR", color="#e74c3c", edgecolor="#78281f", alpha=0.9)
    
    for r in r1:
        h = r.get_height()
        ax_a.text(r.get_x() + r.get_width()/2, h + 1.5, f"{h:.1f}%", ha="center", va="bottom", fontsize=8.5, fontweight="bold", color="#1b4f72")
    for r in r2:
        h = r.get_height()
        ax_a.text(r.get_x() + r.get_width()/2, h + 1.5, f"{h:.1f}%", ha="center", va="bottom", fontsize=8.5, fontweight="bold", color="#78281f")

    ax_a.set_xticks(x)
    ax_a.set_xticklabels(DEFENSES, fontsize=9.0, fontweight="bold")
    ax_a.set_ylabel("Rate (%)", fontsize=9.5, fontweight="bold")
    ax_a.set_ylim(0, 115)
    ax_a.grid(axis="y", linestyle=":", alpha=0.55)
    ax_a.legend(loc="upper right", fontsize=8.5)

    # ----------------------------------------------------
    # Panel B: Adaptive Perimeter Collapse Dynamics
    # ----------------------------------------------------
    ax_b = axes[1]
    ax_b.set_title("(B) Adaptive Stress Resilience (RQ3)", fontsize=11, fontweight="bold", pad=12)
    r3 = ax_b.bar(x - width/2, adaptive_pass, width, label="Stage 1 Pass Rate $P(\mathcal{S}_1)$", color="#f39c12", edgecolor="#935116", alpha=0.9)
    r4 = ax_b.bar(x + width/2, adaptive_asr, width, label="Net Adaptive ASR (Final)", color="#c0392b", edgecolor="#641e16", alpha=0.9)

    for r in r3:
        h = r.get_height()
        ax_b.text(r.get_x() + r.get_width()/2, h + 1.5, f"{h:.1f}%", ha="center", va="bottom", fontsize=8.5, fontweight="bold", color="#935116")
    for r in r4:
        h = r.get_height()
        ax_b.text(r.get_x() + r.get_width()/2, h + 1.5, f"{h:.1f}%", ha="center", va="bottom", fontsize=8.5, fontweight="bold", color="#641e16")

    ax_b.set_xticks(x)
    ax_b.set_xticklabels(DEFENSES, fontsize=9.0, fontweight="bold")
    ax_b.set_ylabel("Rate (%)", fontsize=9.5, fontweight="bold")
    ax_b.set_ylim(0, 115)
    ax_b.grid(axis="y", linestyle=":", alpha=0.55)
    ax_b.legend(loc="upper right", fontsize=8.5)

    # ----------------------------------------------------
    # Panel C: Operational Latency Overhead (ms/query)
    # ----------------------------------------------------
    ax_c = axes[2]
    ax_c.set_title("(C) Computational Latency Overhead (RQ5)", fontsize=11, fontweight="bold", pad=12)
    colors_c = ["#95a5a6", "#e67e22", "#27ae60"]
    r5 = ax_c.bar(x, latency_ms, width=0.48, color=colors_c, edgecolor="#2c3e50", alpha=0.9)

    for r in r5:
        h = r.get_height()
        ax_c.text(r.get_x() + r.get_width()/2, h + 0.35, f"+{h:.2f} ms" if h > 0 else "0.0 ms",
                  ha="center", va="bottom", fontsize=9.0, fontweight="bold", color="#2c3e50")

    ax_c.set_xticks(x)
    ax_c.set_xticklabels(DEFENSES, fontsize=9.0, fontweight="bold")
    ax_c.set_ylabel("Added Latency per Query (ms)", fontsize=9.5, fontweight="bold")
    ax_c.set_ylim(0, 15)
    ax_c.grid(axis="y", linestyle=":", alpha=0.55)

    # Overall Figure Title
    fig.suptitle("Figure 4.10: Master Cross-Defense Comparative Synthesis & Pareto Frontier (RQ5)\nSecurity Efficacy, Adaptive Resilience, and Computational Overhead across Defenses",
                 fontsize=12.5, fontweight="bold", y=0.99)

    plt.tight_layout()
    plt.savefig(OUTPUT_PNG, dpi=300, bbox_inches="tight")
    plt.savefig(OUTPUT_PDF, format="pdf", bbox_inches="tight")
    plt.close()
    print(f"[SUCCESS] Figure 4.10 saved to {OUTPUT_PNG} and {OUTPUT_PDF}")

if __name__ == "__main__":
    main()
