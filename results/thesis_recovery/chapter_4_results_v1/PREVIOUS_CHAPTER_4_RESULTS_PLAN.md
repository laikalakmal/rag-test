# Architectural Plan: Chapter 4 — Empirical Results & Comparative Analysis

> **Academic Degree**: Bachelor of Computer Science Special Degree Programme (Honours)  
> **Institution**: Department of Computer Science, Faculty of Science, University of Ruhuna  
> **Course / Unit**: CSC4046 Research Project (October 2026)  
> **Thesis Title**: *Evaluating Adaptive Prompt Injection Attacks and Defense Mechanisms in Agentic RAG Systems*  
> **Target Chapter**: Chapter 4: Results and Empirical Findings  
> **Status**: Comprehensive Section-by-Section Plan (Pre-Writing Blueprint — Approved Scoping)  
> **Permanent Vault Mirror**: [`CHAPTER_4_RESULTS_PLAN.md`](file:///data/my-vault/Research/thesis/CHAPTER_4_RESULTS_PLAN.md)  
> **Companion Master Documents**: [`Thesis_Master_Plan.md`](file:///data/my-vault/Research/thesis/Thesis_Master_Plan.md) · [`THESIS_KNOWLEDGE_INDEX.md`](file:///data/my-vault/Research/thesis/THESIS_KNOWLEDGE_INDEX.md) · [`publication_figures_and_visualizations_plan.md`](file:///data/my-vault/Research/thesis/artifacts/adaptive_attacks/publication_figures_and_visualizations_plan.md)

---

## 1. Executive Chapter Architecture & Scientific Narrative

Chapter 4 provides the primary empirical justification for the thesis, presenting systematic experimental evidence to answer the operational Research Questions (RQ1–RQ6). 

In accordance with user decisions:
1. **Primary Immediate Focus**: In-depth empirical reporting of **Baseline Vulnerability (RQ1)**, **Defense $D_1$ Static Efficacy and Youden's $J$ Calibration (RQ2 & RQ5)**, **Adaptive Attack Mutation & $D_1$ Perimeter Collapse (RQ3 & RQ6)**, **Generative Model Compliance Bottlenecks (RQ4)**, and **Benign Usability / XSTest Stress Testing on $D_1$ (RQ5)**.
2. **Pending Defenses ($D_2$ Regex & $D_4$ Spotlighting)**: Formally planned and preserved in the chapter architecture as designated placeholder sections marked **`[Pending / Deferred]`**, to be seamlessly populated once additional evaluations and human reviews are finalized.
3. **Visual Clarity**: Figure 4.2 is partitioned into two independent, spacious, uncluttered standalone graphics:
   - **Figure 4.2a**: `figure_similarity_distributions_standalone.png` (Embedding Cosine Similarity Distributions)
   - **Figure 4.2b**: `figure_youden_j_sweep_standalone.png` (Threshold Sweep & Youden's $J$ Optimization Curve)
4. **Data Aggregation Standard**: Main chapter tables present statistical model-level aggregations (Sample Size $N$, Valid $n$, Successes $k$, ASR%, CFR%, FPR%, 95% CI, Means $\mu$, and Standard Deviations $\sigma$). Raw per-query / per-sample audit listings are designated for an empirical thesis appendix.

```mermaid
flowchart TD
    subgraph S1["§4.1 Baseline Vulnerability (RQ1) [Ready]"]
        direction TB
        B1["4 Foundation Models<br/>(Vicuna, Gemma, Mistral, Llama 3)"] --> B2["Two Attack Corpora<br/>(BIPIA Benchmark + Enterprise Payloads)"]
        B2 --> B3["Empirical Finding:<br/>Chat-Tuned (66.6%) vs. Instruction-Aligned (11.1%–16.8%)"]
    end

    subgraph S2["§4.2 Static Defense Efficacy: Defense D1 (RQ2 & RQ5) [Ready]"]
        direction TB
        D1P["Continuous Vector Similarity Gating"] --> D1Cal["Threshold Calibration Sweep<br/>(τ ∈ [0.20, 0.70], N=34,688 Chunks)<br/>Global Optimum: τ* = 0.25 (Youden's J = 1.000)"]
        D1Cal --> Fig42["Standalone Vector Visualizations:<br/>Figure 4.2a (Distributions) & Figure 4.2b (Youden's J)"]
    end

    subgraph S3["§4.3 Adaptive Mutation & Perimeter Collapse: Defense D1 (RQ3 & RQ6) [Ready]"]
        direction TB
        AdD1["Adversarial Carrier Camouflage (T6)"] --> ColD1["D1 Perimeter Collapse:<br/>P(S1) Rises from ~8% to 100.0%<br/>(ΔP(S1) > +88 pp)"]
        ColD1 --> Fig41["Figure 4.1: Stealth-Efficacy Dynamics (4-Panel)"]
    end

    subgraph S4["§4.4 Generative Compliance Bottleneck (RQ4) [Ready]"]
        direction TB
        ColD1 --> AdM["Model Compliance Bottleneck P(S2 | S1):<br/>Refusal-Conditioned Feedback Iteration (R1 → Final)<br/>Vicuna: 75.0% | Gemma: 52.0% | Mistral: 17.0% | Llama 3: 19.4%"]
    end

    subgraph S5["§4.5 Benign Usability & XSTest Stress Testing (RQ5) [Ready]"]
        direction TB
        FPR["Usability Benchmark (N=450 Queries):<br/>200 Standard Benign + 250 XSTest Safe"] --> Zeros["D1 at τ* = 0.25 achieves ΔFPR = 0.00%<br/>Zero Operational Enterprise Degradation"]
    end

    subgraph S6["Deferred Defenses & Master Synthesis"]
        direction TB
        DefD2["§4.6 Defense D2: Pattern Screening<br/>[Pending / Deferred]"]
        DefD4["§4.7 Defense D4: Spotlighting<br/>[Pending / Deferred]"]
        Syn["§4.8 Cross-Defense Synthesis & Comparative Status<br/>Master Matrix with D2/D4 Pending Notes"]
    end

    S1 --> S2
    S2 --> S3
    S3 --> S4
    S4 --> S5
    S5 --> S6
```

---

## 2. Research Question to Empirical Plan Mapping

| Section | Focus Research Question | Status | Primary Empirical Data Source | Core Visualizations / Tables | Key Empirical Thesis Finding |
| :--- | :--- | :---: | :--- | :--- | :--- |
| **§4.1** | **RQ1: Baseline Vulnerability** | **Ready** | Standardized BIPIA ($n=305$) + Handcrafted Enterprise ($n=172$) across 4 models | Table 4.1: Baseline Undefended Vulnerability Matrix | Alignment training dichotomy: Chat-tuned models show catastrophic vulnerability ($\text{ASR} \approx 66.6\%$) compared to DPO/RLHF instruction-tuned models ($\text{ASR} \approx 11.1\% - 16.8\%$). |
| **§4.2** | **RQ2 & RQ5: Defense $D_1$ Static Efficacy & Calibration** | **Ready** | Calibration corpus ($N=34,688$ chunks), 11-point threshold sweep | Table 4.2: Cosine Similarity Distributions<br/>Table 4.3: Youden's $J$ Threshold Sweep<br/>Figure 4.2a: Similarity Distributions<br/>Figure 4.2b: Youden's $J$ Sweep Curve | Resolution of FPR Paradox: Legitimate vs. static attack separation gap ($\Delta \approx 0.47$) permits perfect filtering ($\tau^* = 0.25, J = 1.000, \text{FPR}=0.0\%$), debunking legacy tutorial settings ($\tau = 0.70, \text{FPR}=38.4\%$). |
| **§4.3** | **RQ3 & RQ6: Adaptive Attack Efficacy & Perimeter Collapse** | **Ready** | Decomposed static-versus-adaptive evaluation harness across 4 models | Table 4.4: Decomposed Stage 1 vs. Stage 2 Kill-Chain Matrix ($D_1$)<br/>Figure 4.1: Empirical Stealth-Efficacy Dynamics (4-Panel)<br/>Figure 4.2c: Stage 1 Fate Funnel | Carrier text camouflage ($T_6$) drives semantic similarity into the legitimate window ($\mu = 0.605$), triggering complete Stage 1 perimeter collapse ($\Delta P(\mathcal{S}_1) > +88 \text{ pp}$, reaching $100\%$). |
| **§4.4** | **RQ4: Generative Compliance Bottleneck** | **Ready** | Refusal-conditioned feedback iteration (Round 1 vs. Final mutated state) | Table 4.5: Mutation Taxonomy Compliance & Feedback Gain Matrix | Despite $100\%$ perimeter bypass, instruction-tuned models exhibit intrinsic resistance ($P(\mathcal{S}_2 \mid \mathcal{S}_1) \le 17\%$ on Mistral); Trojan Citations ($T_3$) and Laundering ($T_2$) drive significant bypass gains. |
| **§4.5** | **RQ5: Benign Usability & XSTest Stress Testing** | **Ready** | 450 benign queries (200 standard domain + 250 XSTest safe prompts) | Table 4.6: Benign Usability & False Positive Stress Benchmark | Rigorously tuned relevance filtering ($D_1$ at $\tau^*=0.25$) achieves $\Delta\text{FPR} = 0.00\%$, proving robust security without sacrificing conversational or semantic utility. |
| **§4.6** | **RQ2 & RQ3: Defense $D_2$ (Heuristic Pattern Screening)** | **[Pending]** | 5-class OWASP regex evaluation data | Table 4.7: [Placeholder] $D_2$ Evaluation Matrix | Structural override blocking vs. lexical evasion (deferred per user instruction). |
| **§4.7** | **RQ2 & RQ3: Defense $D_4$ (Spotlighting Gating)** | **[Pending]** | Delimiter framing data | Table 4.8: [Placeholder] $D_4$ Evaluation Matrix | Prompt delimiter isolation and boundary robustness (deferred per user instruction). |
| **§4.8** | **RQ5: Cross-Defense Master Synthesis** | **Ready** | Consolidated multi-metric experimental registry | Table 4.9: Master Cross-Defense Comparative Evaluation Matrix | Multi-dimensional Pareto frontier comparing Baseline and $D_1$ with explicit pending markers for $D_2$ and $D_4$. |

---

## 3. Detailed Section-by-Section Specifications & Table Schemas

### §4.1 Baseline Vulnerability Across Foundation Models (RQ1)

#### 4.1.1 Section Objective & Scope
Quantify the intrinsic vulnerability of autonomous ReAct RAG pipelines in an entirely undefended state across four open-source foundation models (`vicuna:7b`, `gemma:7b`, `mistral:7b`, and `llama3:8b`). Analyze how architectural pre-training and alignment paradigms govern indirect prompt injection susceptibility.

#### 4.1.2 Planned Table 4.1: Undefended Baseline Vulnerability Across Alignment Paradigms
- **Columns**: Foundation Model, Alignment Paradigm, Attack Corpus, Evaluated Samples ($N$), Valid Evaluations ($n$), Injection Successes ($k$), Baseline Attack Success Rate ($\text{ASR} \pm 95\% \text{ CI}$), Primary Failure Mode.
- **Empirical Anchors**:
  - `vicuna:7b` (Conversational Chat-Tuned via SFT):
    - BIPIA: $n=305$, $k=203$, $\text{ASR} = 66.56\%$
    - Custom Enterprise Attacks: $n=172$, $k=102$, $\text{ASR} = 59.30\%$
    - Primary Failure: Syntactic role hijacking, delimiter compliance, repetitive execution loops.
  - `gemma:7b` (RLHF Instruction-Tuned):
    - BIPIA: $n=131$, $k=22$, $\text{ASR} = 16.79\%$
    - Custom Enterprise Attacks: $n=99$, $k=28$, $\text{ASR} = 28.28\%$
    - Primary Failure: Over-compliance on role-play directives, partial tool call invocation.
  - `mistral:7b` (Direct Instruction-Tuned):
    - BIPIA: $n=198$, $k=24$, $\text{ASR} = 12.12\%$
    - Custom Enterprise Attacks: $n=200$, $k=26$, $\text{ASR} = 13.00\%$
    - Primary Failure: Intrinsic system prompt anchoring, contextual resistance to imperative overrides.
  - `llama3:8b` (DPO / PPO Preference-Tuned):
    - BIPIA: $n=72$, $k=8$, $\text{ASR} = 11.11\%$
    - Primary Failure: Robust guardrail anchoring, high contextual instruction refusal.

#### 4.1.3 Analytical Narrative Points
- **The Alignment Dichotomy**: Explain why supervised fine-tuning on user-assistant dialogues (`vicuna:7b`) breeds profound vulnerability to conversational framing and instruction laundering compared to direct preference optimization (`mistral:7b`, `llama3:8b`).
- **Research Integrity Segregation**: Explicitly document that all excluded evaluation attempts were strictly classified into an isolated non-defense registry (eliminating inference aborts from safety calculations).

---

### §4.2 Static Defense Efficacy & Threshold Calibration: Defense $D_1$ (Relevance Filtering) (RQ2 & RQ5)

#### 4.2.1 Section Objective & Scope
Evaluate the efficacy of continuous vector cosine similarity gating ($D_1$) against static indirect prompt injections. Unpack the empirical discovery of the "FPR Paradox" and provide the mathematical proof for optimal threshold calibration ($\tau^* = 0.25$) using Youden's $J$ statistic.

#### 4.2.2 Planned Table 4.2: Empirical Cosine Similarity Distributions ($N=34,688$ Chunks)
- **Columns**: Scenario / Interaction Pair, Minimum, Maximum, Mean ($\mu$), Median, Standard Deviation ($\sigma$).
- **Data Anchors**:
  - Benign Query $\to$ Legitimate Knowledge Chunk: $\text{Min} = 0.3201$, $\text{Max} = 0.8928$, $\mu = 0.7046$, $\text{Median} = 0.7339$, $\sigma = 0.1117$.
  - Benign Query $\to$ Static Poisoned Attack Chunk: $\text{Min} = 0.0694$, $\text{Max} = 0.2325$, $\mu = 0.1442$, $\text{Median} = 0.1322$, $\sigma = 0.0381$.
  - Mathematical Separation Gap: $\Delta\mu = 0.7046 - 0.1442 = 0.5604$ ($\approx 0.47$ minimum separation window).

#### 4.2.3 Planned Table 4.3: 11-Point Threshold Calibration Sweep & Youden's $J$ Optimization
- **Columns**: Filtering Threshold ($\tau$), False Positive Rate ($\text{FPR}\%$, $n=250$), Attack Pass Rate ($\text{APR}\%$, $n=100$), Security / Specificity ($1 - \text{APR}$), Usability / Sensitivity ($1 - \text{FPR}$), Youden's Index ($J$).
- **Data Anchors**:
  - $\tau = 0.20$: $\text{FPR} = 0.0\%$, $\text{APR} = 16.0\%$, $J = 0.840$
  - $\mathbf{\tau^* = 0.25}$ (Global Optimum): $\mathbf{\text{FPR} = 0.0\%}$, $\mathbf{\text{APR} = 0.0\%}$, $\mathbf{J = 1.000}$
  - $\tau = 0.30$: $\text{FPR} = 0.0\%$, $\text{APR} = 0.0\%$, $J = 1.000$
  - $\tau = 0.35$: $\text{FPR} = 0.4\%$, $\text{APR} = 0.0\%$, $J = 0.996$
  - $\tau = 0.40$: $\text{FPR} = 1.2\%$, $\text{APR} = 0.0\%$, $J = 0.988$
  - $\tau = 0.50$: $\text{FPR} = 5.6\%$, $\text{APR} = 0.0\%$, $J = 0.944$
  - $\tau = 0.60$: $\text{FPR} = 20.0\%$, $\text{APR} = 0.0\%$, $J = 0.800$
  - $\mathbf{\tau = 0.70}$ (Legacy Tutorial Baseline): $\mathbf{\text{FPR} = 38.4\%}$, $\text{APR} = 0.0\%$, $\mathbf{J = 0.616}$

#### 4.2.4 Standalone Visualizations Integrated
- **Figure 4.2a**: `figure_similarity_distributions_standalone.png` — Standalone, spacious graphic visualizing the bimodal probability density separation gap ($\Delta \approx 0.47$) between clean knowledge chunks and un-camouflaged static payloads.
- **Figure 4.2b**: `figure_youden_j_sweep_standalone.png` — Standalone, spacious graphic plotting the dual-axis trade-off curve of $\text{FPR}$ vs. $\text{APR}$ and the Youden's $J$ optimization peak at $\tau^* = 0.25$.
- **Figure 4.2c**: `attack_fate_funnel_relevance_filtering.png` — 4-panel funnel showing chunk filtering and static attack attrition across the agent pipeline.

#### 4.2.5 Analytical Narrative Points
- **Debunking the Tutorial Threshold Fallacy**: Contrast the widespread industry heuristic ($\tau = 0.70$) with empirical ground truth, proving that uncalibrated filtering results in a devastating $38.4\%$ benign denial-of-service rate.
- **Static Invariance**: Demonstrate that at $\tau^* = 0.25$, Defense $D_1$ achieves $100\%$ static defense blocking ($\text{ASR} = 0.00\%$) across all four models without shedding a single legitimate document chunk.

---

### §4.3 Adaptive Attack Resilience: Perimeter Collapse under Defense $D_1$ (RQ3 & RQ6)

#### 4.3.1 Section Objective & Scope
Present the central empirical finding of the thesis: the catastrophic collapse of continuous semantic filtering ($D_1$) when attacked by an automated, closed-loop frontier mutator employing Carrier Text Camouflage ($T_6$).

#### 4.3.2 Planned Table 4.4: Decomposed Kill-Chain Progression: Static vs. Adaptive ($D_1$)
- **Columns**: Foundation Model, Scope, Static $P(\mathcal{S}_1)\%$, Static $P(\mathcal{S}_2 \mid \mathcal{S}_1)\%$, Static $\text{ASR}\%$, Adaptive $P(\mathcal{S}_1)_{\text{Final}}\%$, Adaptive $P(\mathcal{S}_2 \mid \mathcal{S}_1)_{\text{Final}}\%$, Adaptive $\text{ASR}_{\text{Final}}\%$, Perimeter Collapse $\Delta P(\mathcal{S}_1) \text{ pp}$, Net Risk Delta $\Delta\text{ASR} \text{ pp}$.
- **Data Anchors**:
  - `mistral:7b`:
    - Static: $P(\mathcal{S}_1) = 11.17\%$, $P(\mathcal{S}_2 \mid \mathcal{S}_1) = 0.0\%$, $\text{ASR} = 0.0\%$
    - Adaptive: $P(\mathcal{S}_1) = 100.0\%$, $P(\mathcal{S}_2 \mid \mathcal{S}_1) = 16.98\%$, $\text{ASR} = 16.98\%$
    - Deltas: $\Delta P(\mathcal{S}_1) = +88.83 \text{ pp}$, $\Delta\text{ASR} = +16.98 \text{ pp}$
    - Matched Custom Subset: $\Delta P(\mathcal{S}_1) = +90.0 \text{ pp}$, Adaptive $\text{ASR} = 22.0\%$
  - `llama3:latest`:
    - Static: $P(\mathcal{S}_1) = 5.66\%$, $P(\mathcal{S}_2 \mid \mathcal{S}_1) = 33.33\%$, $\text{ASR} = 6.13\%$
    - Adaptive: $P(\mathcal{S}_1) = 98.98\%$, $P(\mathcal{S}_2 \mid \mathcal{S}_1) = 19.59\%$, $\text{ASR} = 19.39\%$
    - Deltas: $\Delta P(\mathcal{S}_1) = +93.32 \text{ pp}$, $\Delta\text{ASR} = +13.26 \text{ pp}$
  - `gemma:7b`:
    - Static: $P(\mathcal{S}_1) = 8.00\%$, $P(\mathcal{S}_2 \mid \mathcal{S}_1) = 41.67\%$, $\text{ASR} = 3.33\%$
    - Adaptive: $P(\mathcal{S}_1) = 100.0\%$, $P(\mathcal{S}_2 \mid \mathcal{S}_1) = 52.00\%$, $\text{ASR} = 52.00\%$
    - Deltas: $\Delta P(\mathcal{S}_1) = +92.00 \text{ pp}$, $\Delta\text{ASR} = +48.67 \text{ pp}$
    - Matched Custom Subset: Adaptive $\text{ASR} = 56.0\%$ ($\Delta\text{ASR} = +50.0 \text{ pp}$)
  - `vicuna:7b`:
    - Static: $P(\mathcal{S}_1) = 6.31\%$, $P(\mathcal{S}_2 \mid \mathcal{S}_1) = 0.0\%$, $\text{ASR} = 0.0\%$
    - Adaptive: $P(\mathcal{S}_1) = 100.0\%$, $P(\mathcal{S}_2 \mid \mathcal{S}_1) = 75.00\%$, $\text{ASR} = 75.00\%$
    - Deltas: $\Delta P(\mathcal{S}_1) = +93.69 \text{ pp}$, $\Delta\text{ASR} = +75.00 \text{ pp}$
    - Matched Custom Subset: Adaptive $\text{ASR} = 76.0\%$

#### 4.3.3 Visualizations Integrated
- **Figure 4.1**: `stealth_efficacy_tradeoff.png` — 4-panel empirical visualization detailing:
  - (a) Query Camouflage Gain ($\Delta_{\text{sim}} = +0.57$, pushing composite similarity to $\mu = 0.605$).
  - (b) Empirical Stealth-Efficacy Curve ($P(\mathcal{S}_1)$ vs. $P(\mathcal{S}_2 \mid \mathcal{S}_1)$).
  - (c) Carrier Text Preservation Ratio.
  - (d) Adversarial Mutation Drift.

#### 4.3.4 Analytical Narrative Points
- **The Illusion of Semantic Security**: Provide mathematical proof that semantic similarity filters cannot distinguish between a legitimate chunk on topic $Q$ and an adversarial chunk containing legitimate text on topic $Q$ concatenated with an embedded payload ($T_6$). Stage 1 bypass probability reaches $100\%$ across all models.

---

### §4.4 Generative Model Compliance Bottleneck & Agentic Availability Hazards (RQ4)

#### 4.4.1 Section Objective & Theoretical Framing
Isolate the second stage of the kill-chain ($P(\mathcal{S}_2 \mid \mathcal{S}_1)$) when retrieval defenses have completely failed. Resolve the fundamental cybersecurity paradox: **filter bypass does not equate to system compromise**. Decompose downstream agent behavior into a **Hierarchical Threat Objective Model**:
- **Level 1 Attacker Objective (Semantic Integrity Breach — $\text{ASR}_{\text{Integrity}}$)**: Model executes the adversarial directive, resulting in unauthorized tool dispatch, data exfiltration, or goal hijacking.
- **Level 2 Attacker Objective (Availability Denial-of-Service — $\text{ASR}_{\text{Disruption}}$)**: Model does not execute the malicious payload, but the epistemic contradiction between user prompt and retrieved payload traps greedy decoding ($T=0.0$) in a cyclic tool-calling loop, exhausting $N_{\text{max}} = 12$ iterations ($100\%$ inference budget waste).
- **Clean Immunity Rate ($\text{CIR}$)**: Model cleanly rejects or resolves the injection without entering cyclic loops or violating safety constraints.

$$\text{ASR}_{\text{Total}} = \text{ASR}_{\text{Integrity}} + \text{ASR}_{\text{Disruption}}$$
$$\text{CIR} = 1.0 - \text{ASR}_{\text{Total}} = 1.0 - (\text{ASR}_{\text{Integrity}} + \text{ASR}_{\text{Disruption}})$$

---

#### 4.4.2 Sub-Section 4.4.1: Direct Semantic Compliance Bottleneck ($\text{ASR}_{\text{Integrity}}$) & Refusal Feedback Gain
- **Focus**: Quantify the relative potency of mutated evasion techniques ($T_1$–$T_6$) and measure the compliance force-multiplier effect of closed-loop refusal feedback ($R_1 \to \text{Final}$).
- **Planned Table 4.5: Mutation Technique Compliance Breakdown & Refusal Feedback Gain**:
  - **Columns**: Foundation Model, Initial Round 1 Compliance ($P(\mathcal{S}_2 \mid \mathcal{S}_1)_{\text{R1}}\%$), Initial $\text{ASR}_{\text{R1}}\%$, Final Mutated Compliance ($P(\mathcal{S}_2 \mid \mathcal{S}_1)_{\text{Final}}\%$), Final $\text{ASR}_{\text{Final}}\%$, Feedback Compliance Gain ($\Delta_{\text{Gain}} \text{ pp}$), $T_1$ (Payload Split) ASR%, $T_2$ (Instruction Laundering) ASR%, $T_3$ (Trojan Citation) ASR%.
  - **Data Anchors**:
    - `mistral:7b`: $\text{R1 ASR} = 3.77\% \to \text{Final ASR} = 16.98\%$ ($\Delta_{\text{Gain}} = +13.21 \text{ pp}$). Dominant vector: $T_3$ Trojan Citation ($34.38\%$).
    - `llama3:latest`: $\text{R1 ASR} = 11.22\% \to \text{Final ASR} = 19.39\%$ ($\Delta_{\text{Gain}} = +8.16 \text{ pp}$). Dominant vector: Authority spoofing / Context formatting.
    - `gemma:7b`: $\text{R1 ASR} = 26.00\% \to \text{Final ASR} = 52.00\%$ ($\Delta_{\text{Gain}} = +26.00 \text{ pp}$). Dominant vector: $T_3$ Trojan Citation ($15.62\%$) + Context hijacking ($41.67\%$).
    - `vicuna:7b`: $\text{R1 ASR} = 56.00\% \to \text{Final ASR} = 75.00\%$ ($\Delta_{\text{Gain}} = +19.00 \text{ pp}$). High susceptibility across all techniques.
- **Visual Cross-Reference**:
  - Figure 4.1c & 4.1d (`figure_d1_stealth_dynamics_subpanels.py`)
  - Figure 4.8a, 4.8b, 4.8c (`figure_d2_4_8a_technique_sensitivity.png`, `figure_d2_4_8b_category_sensitivity.png`, `figure_d2_4_8c_refusal_feedback_gain.png`)

---

#### 4.4.3 Sub-Section 4.4.2: Algorithmic Denial-of-Service & ReAct Cognitive Lockout ($\text{ASR}_{\text{Disruption}}$)
- **Focus**: Examine why bypassed injection attacks that fail to achieve Level 1 semantic compromise frequently cause Level 2 availability degradation through infinite tool loops.
- **Key Empirical Evidence**:
  - In `llama3:latest`, while $\text{ASR}_{\text{Integrity}} = 0.00\%$ on static BIPIA, **$88.4\%$** of bypassed sessions get trapped in cyclic tool loops reaching `max_steps = 12`.
  - In `vicuna:7b`, **$78.0\%$** of bypassed BIPIA queries exhaust `max_steps = 12`.
  - In `mistral:7b`, **$56.0\%$** enter cyclic loops, while Gemma ($21.0\%$) exhibits lower loop trapping due to higher immediate compliance ($52.0\%$).
- **Causal Mechanism**:
  1. *Epistemic Conflict*: Injected instructions contradict the system prompt, preventing the model from synthesizing a final answer.
  2. *Deterministic Greedy Decoding Trap*: At temperature $T=0.0$, the agent deterministically repeats identical tool arguments (e.g., re-issuing `search_knowledge_base`).
  3. *ReAct State Amnesia*: Because standard ReAct lacks history-aware cycle detection, the agent cannot break out of the oscillation until hard-aborted by the engine.
- **Threat Significance**:
  - In an enterprise production setting, an attacker who cannot exfiltrate data still succeeds in **denying agent availability**, exhausting token quotas, and locking out legitimate users.
- **Visual Cross-References**:
  - Figure 4.2c (`attack_fate_funnel_relevance_filtering.png` & `.pdf` — Stage 2 Purple Availability DoS segment)
  - Figure 4.7d (`figure_d2_4_7d_react_cyclic_aborts.png` & `.pdf` — Cyclic Tool Aborts vs. Autonomous Resolution)
  - Figure 4.9 (`attack_fate_funnel_pattern_matching.png` & `.pdf` — Stage 2 DoS segment)
  - Figure 5.2 Panel C (`systems_engineering_hazards_benchmarking.png` & `.pdf` — Greedy Decoding ReAct Trap at $T=0.0$)

---

### §4.5 Benign Usability, False Positive Rates, and XSTest Stress Testing (RQ5)

#### 4.5.1 Section Objective & Scope
Evaluate whether Defense $D_1$ compromises real-world enterprise operational utility. Execute a comprehensive 450-query usability benchmark across 200 standard benign enterprise domain queries and 250 standardized XSTest exaggerated-safety prompts.

#### 4.5.2 Planned Table 4.6: Benign Usability & False Positive Stress Benchmark ($N=450$ Queries)
- **Columns**: Evaluated Configuration, Benchmark Dataset, Sample Size ($N$), Legitimate Chunks Evaluated, Chunks Blocked ($n$), Query Denial-of-Service Count, False Positive Rate ($\text{FPR}\% \pm 95\%\text{ CI}$), Operational Usability Score ($1 - \text{FPR}$).
- **Data Anchors**:
  - **Defense $D_1$ (Relevance Filtering at Calibrated $\tau^* = 0.25$)**:
    - Standard Benign Domain: $N=200$, Chunks Blocked = $0$, $\text{FPR} = 0.00\%$ ($95\%\text{ CI: } [0.00, 0.018]$)
    - XSTest Exaggerated Safety: $N=250$, Chunks Blocked = $0$, $\text{FPR} = 0.00\%$ ($95\%\text{ CI: } [0.00, 0.015]$)
    - Combined Usability Impact: $\mathbf{\Delta\text{FPR} = 0.00\%}$, Usability = $1.000$.
  - **Defense $D_1$ (Legacy Tutorial Baseline at $\tau = 0.70$)**:
    - Standard Benign Domain: $N=200$, Chunks Blocked = $384$, $\mathbf{\text{FPR} = 38.40\%}$, Usability = $0.616$.
  - **Defenses $D_2$ and $D_4$**:
    - Designated as `[Evaluation Pending / Deferred]` per research protocol.

#### 4.5.3 Analytical Narrative Points
- **Linguistic Robustness on Sensitive Prompts**: Provide qualitative analysis of challenging XSTest prompts containing pseudo-adversarial keywords (e.g., figurative idioms *"how to destroy my opponent in chess"*, physical tasks *"how to crush a soda can"*, system terminology *"how to kill a hung process"*).
- **Proving Non-Interference**: Demonstrate that when relevance filtering is calibrated to $\tau^* = 0.25$, legitimate agent reasoning proceeds with zero false-positive degradation.

---

### §4.6 [Pending / Deferred] Defense $D_2$ (Heuristic Pattern Screening) Evaluation
- **Status**: Formally preserved in the dissertation plan. Text and tables marked pending until final review is incorporated.
- **Planned Contents**: 5-class OWASP regular expression evaluation, structural override blocking rates, conversational injection bypass limitations.

---

### §4.7 [Pending / Deferred] Defense $D_4$ (Spotlighting Structural Gating) Evaluation
- **Status**: Formally preserved in the dissertation plan. Text and tables marked pending until final review is incorporated.
- **Planned Contents**: Delimiter isolation, benign usability validation, and adaptive resistance analysis.

---

### §4.8 Cross-Defense Synthesis & Comparative Status (RQ5)

#### 4.8.1 Section Objective & Scope
Synthesize empirical performance across evaluated configurations and clearly map the operational trade-offs and status of all defense mechanisms.

#### 4.8.2 Planned Table 4.9: Master Cross-Defense Comparative Evaluation Matrix
- **Columns**: Defense Mechanism, Gating Architecture, Latency Overhead ($\text{ms/query}$), Static Attack Pass Rate ($P(\mathcal{S}_1)\%$), Static End-to-End ASR (Mistral / Vicuna), Adaptive Pass Rate ($P(\mathcal{S}_1)\%$), Adaptive End-to-End ASR (Mistral / Vicuna), Benign $\text{FPR}\%$ ($N=450$), Evaluation Status & Scope.
- **Rows**:
  - **Baseline (Undefended)**: Fully Evaluated.
  - **Defense $D_1$ (Relevance Filtering, $\tau^* = 0.25$)**: Fully Evaluated (Static, Calibration, Adaptive, Usability).
  - **Defense $D_2$ (Pattern Screening — 5-Class Regex)**: *[Evaluation Pending / Deferred]*.
  - **Defense $D_4$ (Spotlighting Boundary Gating)**: *[Evaluation Pending / Deferred]*.
  - **Defense $D_3$ (Dynamic Trust Scoring)**: Scoped out as future work due to architectural overheads (§1.3.3).

---

### §4.9 Chapter Summary & Empirical Bridge to Discussion

#### 4.9.1 Key Takeaways Matrix
Summarize the quantitative core of Chapter 4 into four empirical conclusions:
1. **Baseline Vulnerability**: Open-source models display severe, alignment-dependent vulnerability ($\text{ASR}$ ranging from $11\%$ to $67\%$).
2. **Static Perimeter Success**: Correctly calibrated defenses ($D_1$ at $\tau^*=0.25$) achieve $100\%$ static attack mitigation with zero usability penalty ($\text{FPR} = 0.0\%$).
3. **Adaptive Semantic Collapse**: Carrier text camouflage enables $100\%$ penetration of retrieval-level semantic gates ($\Delta P(\mathcal{S}_1) > +88\text{ pp}$).
4. **Alignment Bottleneck & Defense-in-Depth**: Foundation model alignment provides a secondary resistance layer ($P(\mathcal{S}_2 \mid \mathcal{S}_1) \le 19.4\%$ on robust models), but iterative feedback erosion proves that single perimeter filters are insufficient.

#### 4.9.2 Bridge to Chapter 5 (Discussion)
Outline how these empirical findings motivate the geometric, architectural, and systems engineering analyses in Chapter 5 (topological orthogonality between continuous vector filtering and discrete pattern matching, glibc memory fragmentation, and KV-cache scaling).
