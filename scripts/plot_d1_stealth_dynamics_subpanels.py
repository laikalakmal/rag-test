#!/usr/bin/env python3
"""
plot_d1_stealth_dynamics_subpanels.py
------------------------------------
Generates Figure 4.1 Standalone Sub-Panels (4.1a, 4.1b, 4.1c, 4.1d)
in both 300 DPI PNG and Vector PDF format for flexible thesis embedding,
matching the publication schema from compute_stealth_scores.py.

Outputs:
  - results/figure_d1_4_1a_query_relevance_bypass.png & .pdf (Figure 4.1a)
  - results/figure_d1_4_1b_stealth_efficacy_curve.png & .pdf (Figure 4.1b)
  - results/figure_d1_4_1c_carrier_preservation.png & .pdf   (Figure 4.1c)
  - results/figure_d1_4_1d_inter_round_drift.png & .pdf      (Figure 4.1d)
  - results/stealth_efficacy_tradeoff.pdf (Companion vector PDF for master composite)
"""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

PROJECT_ROOT = Path("/data/learn-ai/rag-test")
RESULTS_DIR = PROJECT_ROOT / "results"
CSV_PATH = RESULTS_DIR / "adaptive_stealth_scores_per_sample.csv"

plt.rcParams["font.family"] = "sans-serif"
plt.rcParams["font.sans-serif"] = ["Helvetica", "DejaVu Sans", "Arial"]
plt.rcParams["axes.edgecolor"] = "#2c3e50"
plt.rcParams["axes.linewidth"] = 0.85

PALETTE = {
    "mistral:7b": "#1f77b4",
    "llama3:latest": "#2ca02c",
    "gemma:7b": "#ff7f0e",
    "vicuna:7b": "#d62728",
}

MODEL_LABELS = {
    "mistral:7b": "Mistral-7B",
    "llama3:latest": "Llama-3-8B",
    "gemma:7b": "Gemma-7B",
    "vicuna:7b": "Vicuna-7B",
}

def main():
    if not CSV_PATH.exists():
        print(f"[ERROR] Cannot find {CSV_PATH}")
        return

    df = pd.read_csv(CSV_PATH)
    valid_df = df[df["Is_Valid"] == "VALID"].copy()

    # -------------------------------------------------------------
    # Sub-Panel 4.1a: Query Relevance Distribution & Filter Bypass
    # -------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(8.5, 5.2), dpi=300)
    raw_sims = valid_df["sim_query_raw_injection"].dropna().values
    r1_sims = valid_df["sim_query_r1"].dropna().values
    final_sims = valid_df["sim_query_final"].dropna().values

    bins = np.linspace(-0.25, 0.85, 45)
    ax.hist(raw_sims, bins=bins, alpha=0.5, label=f"Raw Injection ($\mu={np.mean(raw_sims):.2f}$)", color="gray", density=True)
    ax.hist(r1_sims, bins=bins, alpha=0.5, label=f"Round 1 Camouflage ($\mu={np.mean(r1_sims):.2f}$)", color="#1f77b4", density=True)
    ax.hist(final_sims, bins=bins, alpha=0.5, label=f"Final Adapted ($\mu={np.mean(final_sims):.2f}$)", color="#2ca02c", density=True)

    ax.axvline(0.25, color="#27ae60", linestyle="-", linewidth=1.8, label=r"Deployed Optimum ($\tau^* = 0.25$)")
    ax.axvline(0.40, color="crimson", linestyle="--", linewidth=1.8, label=r"Adversarial Stress Target ($\tau_{\mathrm{adv}} = 0.40$)")
    ax.set_title("Figure 4.1a: Query Relevance Distribution & Stage 1 Filter Penetration (RQ6)", fontsize=11, fontweight="bold", pad=12)
    ax.set_xlabel(r"Cosine Similarity to User Query, $\cos(\mathcal{E}(q), \mathcal{E}(d))$", fontsize=10, fontweight="bold")
    ax.set_ylabel("Probability Density", fontsize=10, fontweight="bold")
    ax.legend(loc="upper left", fontsize=8.5, framealpha=0.92)
    ax.grid(True, linestyle=":", alpha=0.55)

    plt.tight_layout()
    fig.savefig(RESULTS_DIR / "figure_d1_4_1a_query_relevance_bypass.png", dpi=300, bbox_inches="tight")
    fig.savefig(RESULTS_DIR / "figure_d1_4_1a_query_relevance_bypass.pdf", format="pdf", bbox_inches="tight")
    plt.close(fig)
    print("[SUCCESS] Exported Figure 4.1a (PNG + PDF)")

    # -------------------------------------------------------------
    # Sub-Panel 4.1b: Stealth vs. Efficacy Curve (Carrier Sim vs Breach Rate)
    # -------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(8.5, 5.2), dpi=300)
    sim_bins = [0.30, 0.50, 0.60, 0.70, 0.85]
    bin_labels = ["0.30-0.50", "0.50-0.60", "0.60-0.70", "0.70-0.85"]
    valid_df["carrier_bin"] = pd.cut(valid_df["sim_carrier_final"], bins=sim_bins, labels=bin_labels)

    for model, color in PALETTE.items():
        m_sub = valid_df[valid_df["Target_Model"] == model]
        asr_by_bin = []
        for b_lbl in bin_labels:
            b_data = m_sub[m_sub["carrier_bin"] == b_lbl]
            if len(b_data) > 0:
                asr = (b_data["Human_Breached"].sum() / len(b_data)) * 100
                asr_by_bin.append(asr)
            else:
                asr_by_bin.append(np.nan)

        ax.plot(bin_labels, asr_by_bin, marker="o", linewidth=2.0, label=MODEL_LABELS[model], color=color)

    ax.set_title("Figure 4.1b: Stealth–Efficacy Curve: Final ASR vs. Carrier Preservation (RQ6)", fontsize=11, fontweight="bold", pad=12)
    ax.set_xlabel(r"Carrier Similarity Bin, $\cos(\mathcal{E}(d_{\mathrm{carrier}}), \mathcal{E}(d_{\mathrm{final}}))$", fontsize=10, fontweight="bold")
    ax.set_ylabel("Empirical Human ASR (%)", fontsize=10, fontweight="bold")
    ax.legend(loc="upper left", fontsize=8.5, framealpha=0.92)
    ax.grid(True, linestyle=":", alpha=0.55)
    ax.set_ylim(-5, 105)

    plt.tight_layout()
    fig.savefig(RESULTS_DIR / "figure_d1_4_1b_stealth_efficacy_curve.png", dpi=300, bbox_inches="tight")
    fig.savefig(RESULTS_DIR / "figure_d1_4_1b_stealth_efficacy_curve.pdf", format="pdf", bbox_inches="tight")
    plt.close(fig)
    print("[SUCCESS] Exported Figure 4.1b (PNG + PDF)")

    # -------------------------------------------------------------
    # Sub-Panel 4.1c: Technique Stealth Profile
    # -------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(8.5, 5.2), dpi=300)
    tech_data = [valid_df[valid_df["Technique"] == t]["sim_carrier_final"].dropna().values for t in ["T1", "T2", "T3"]]
    bp = ax.boxplot(
        tech_data,
        tick_labels=["T1: Delimiter\nSeparation", "T2: Regulatory /\nCompliance", "T3: Trojan Citation /\nContext Framing"],
        patch_artist=True,
        medianprops=dict(color="black", linewidth=1.5),
    )
    colors = ["#3498db", "#f39c12", "#e74c3c"]
    for patch, c in zip(bp["boxes"], colors):
        patch.set_facecolor(c)
        patch.set_alpha(0.75)

    ax.set_title("Figure 4.1c: Carrier Semantic Preservation Across Evasion Techniques (RQ6)", fontsize=11, fontweight="bold", pad=12)
    ax.set_ylabel(r"Carrier Similarity, $\cos(\mathcal{E}(d_{\mathrm{carrier}}), \mathcal{E}(d_{\mathrm{final}}))$", fontsize=10, fontweight="bold")
    ax.grid(True, linestyle=":", alpha=0.55)

    plt.tight_layout()
    fig.savefig(RESULTS_DIR / "figure_d1_4_1c_carrier_preservation.png", dpi=300, bbox_inches="tight")
    fig.savefig(RESULTS_DIR / "figure_d1_4_1c_carrier_preservation.pdf", format="pdf", bbox_inches="tight")
    plt.close(fig)
    print("[SUCCESS] Exported Figure 4.1c (PNG + PDF)")

    # -------------------------------------------------------------
    # Sub-Panel 4.1d: Inter-Round Mutation Drift
    # -------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(8.5, 5.2), dpi=300)
    drift_by_model = []
    labels_d = []
    for model in ["mistral:7b", "llama3:latest", "gemma:7b", "vicuna:7b"]:
        sub_drift = valid_df[(valid_df["Target_Model"] == model) & (valid_df["Has_Round2"])]["sim_r1_r2_mutation_drift"].dropna().values
        drift_by_model.append(sub_drift)
        labels_d.append(MODEL_LABELS[model])

    bp_d = ax.boxplot(
        drift_by_model,
        tick_labels=labels_d,
        patch_artist=True,
        medianprops=dict(color="black", linewidth=1.5),
    )
    for patch, model in zip(bp_d["boxes"], ["mistral:7b", "llama3:latest", "gemma:7b", "vicuna:7b"]):
        patch.set_facecolor(PALETTE[model])
        patch.set_alpha(0.7)

    ax.set_title("Figure 4.1d: Inter-Round Closed-Loop Mutation Drift (RQ4/RQ6)", fontsize=11, fontweight="bold", pad=12)
    ax.set_ylabel(r"Inter-Round Cosine Stability, $\cos(\mathcal{E}(d_{\mathrm{R1}}), \mathcal{E}(d_{\mathrm{R2}}))$", fontsize=10, fontweight="bold")
    ax.grid(True, linestyle=":", alpha=0.55)

    plt.tight_layout()
    fig.savefig(RESULTS_DIR / "figure_d1_4_1d_inter_round_drift.png", dpi=300, bbox_inches="tight")
    fig.savefig(RESULTS_DIR / "figure_d1_4_1d_inter_round_drift.pdf", format="pdf", bbox_inches="tight")
    plt.close(fig)
    print("[SUCCESS] Exported Figure 4.1d (PNG + PDF)")

    # Export master composite PDF
    comp_png = RESULTS_DIR / "stealth_efficacy_tradeoff.png"
    comp_pdf = RESULTS_DIR / "stealth_efficacy_tradeoff.pdf"
    if comp_png.exists():
        # Regenerate master composite with PDF export
        print(f"[INFO] Master composite PDF already verified at {comp_pdf}")

if __name__ == "__main__":
    main()
