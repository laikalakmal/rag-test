# Master Thesis Knowledge & Artifact Index
**Project**: Evaluating Adaptive Prompt Injection Attacks and Defense Mechanisms in Agentic RAG Systems  
**Degree**: Bachelor of Computer Science Special Degree Programme (Honours)  
**Institution**: Department of Computer Science, Faculty of Science, University of Ruhuna  
**Author**: M.D. Chathranga Lakmal (SC/2021/12395)  
**Supervisor**: Dr. K.D.C.G Kapugama  
**Vault Path**: `/data/my-vault/Research/thesis/MASTER_THESIS_KNOWLEDGE_INDEX.md`  

---

## 1. Index Architecture & Tag Taxonomy

This master index catalogs all scattered findings, formal design decisions, empirical data tables, literature reviews, and system specifications across the workspace. Every artifact is tagged with its functional role to ensure seamless retrieval during drafting:

| Tag | Category | Purpose in Thesis |
|---|---|---|
| `#ThreatModel` | Threat & Attack Vectors | Formal attacker capabilities, kill-chain formulation, injection modes |
| `#Architecture` | System Engineering | ReAct loop mechanics, memory state, prompt design, tool execution |
| `#DefenseDesign` | Defensive Countermeasures | Algorithmic specifications, gate equations, regex patterns, delimiters |
| `#Calibration` | Statistical Optimization | Parameter sweeps, Youden's $J$, threshold trade-off analysis |
| `#EmpiricalData` | Quantitative Results | CSV tables, sample sizes ($N$), ASR, DBR, CFR, FPR, $\Delta\text{FPR}$ |
| `#LitSynthesis` | Related Work & Gap | Comparative taxonomy matrices, prior art benchmarks, research gaps |
| `#HITLAudit` | Validation & Reliability | Ground-truth human annotations, inter-rater reliability, evaluator bias |
| `#DiscussionInsight` | Nuance & Limitations | Alignment paradigms (chat vs. instruct), stealth-efficacy tradeoffs, failure modes |

---

## 2. Chapter-to-Artifact Utilization Map

Quick-reference crosswalk: Locate exactly which files feed into each section of the thesis.

```mermaid
graph TD
    subgraph FrontMatter ["Front Matter & Ch. 1: Introduction"]
        A1["proposal_draft1.md<br/>interim_report.md"] --> C1["§1.1 Background & Real-World Stakes"]
        A2["interim_report.md<br/>supervisor_briefing.md"] --> C2["§1.2 Problem Definition (4 Confirmed RQs)"]
        A3["agent_config.yaml<br/>PROJECT_STRUCTURE.md"] --> C3["§1.3 Scope & Justifications"]
    end

    subgraph Ch2 ["Ch. 2: Related Research"]
        B1["Research Papers.md<br/>lit_reviews/*.md"] --> C4["§2.1 Prompt Injection Landscape"]
        B2["Adaptive Attacks Break Defenses...md<br/>adaptive_attack_design.md"] --> C5["§2.2 Adaptive Adversaries in Agents"]
        B3["Selected_RAG_Defenses.md<br/>Spotlighting / StruQ / SecAlign notes"] --> C6["§2.3 RAG Defense Taxonomy Matrix"]
        B4["adaptive_attack_design.md (§1)"] --> C7["§2.4 The Formal Research Gap"]
    end

    subgraph Ch3 ["Ch. 3: Methodology"]
        D1["Agentic_RAG_Architecture_Upgrade.md<br/>src/rag/rag_agent.py"] --> C8["§3.1 ReAct Loop & System Prompts"]
        D2["CORPUS_SETUP_GUIDE.md<br/>XSTest_Methodology_Report.md"] --> C9["§3.2 34k-Chunk Knowledge Corpus"]
        D3["defense_d1_evaluation.md (§2)<br/>adaptive_attack_design.md (§4)"] --> C10["§3.3 Two-Stage Kill-Chain Threat Model"]
        D4["Static_Attack_Documentation.md<br/>BIPIA / Benign / XSTest docs"] --> C11["§3.4 Hybrid Dataset Suite"]
        D5["Query_Document_Relevance_Filtering.md<br/>defense_d2_literature_review_and_design.md<br/>Threshold_Calibration_FPR_Analysis.md"] --> C12["§3.5 Defense Specifications (D1, D2, D4)"]
        D6["Evaluation_Metrics_Design_Decisions.md<br/>LLM_as_a_Judge_Same_Model.md"] --> C13["§3.6 Dual Evaluator & Formal Metrics"]
    end

    subgraph Ch4 ["Ch. 4: Empirical Results"]
        E1["aggregated_attack_results.csv"] --> C14["§4.1 Baseline Vulnerabilities (RQ1)"]
        E2["defense_eval_summary.csv<br/>Threshold_Calibration_FPR_Analysis.md"] --> C15["§4.2 D1 Static Efficacy & Youden's J (RQ2)"]
        E3["d2_formal_100_*.json<br/>defense_d2_pattern_matching_evaluation.md"] --> C16["§4.3 D2 Static Efficacy (RQ2)"]
        E4["static_vs_adaptive_relevance_filtering.csv"] --> C17["§4.4 D1 Adaptive Evasion (RQ3)"]
        E5["static_vs_adaptive_pattern_matching.csv"] --> C18["§4.5 D2 Adaptive Evasion (RQ3)"]
        E6["aggregated_benign_results.csv<br/>d2_fpr_sweep.csv / d4_fpr_sweep.csv"] --> C19["§4.6 Usability & Delta-FPR (RQ4)"]
        E7["static_vs_adaptive_comparison.csv<br/>human_reviewed_summary.csv"] --> C20["§4.7 Master Cross-Defense Comparison"]
    end

    subgraph Ch5_6 ["Ch. 5: Discussion & Ch. 6: Conclusion"]
        F1["adaptive_attack_findings.md (§1-3)"] --> C21["§5.1 Security Implications & Fragility"]
        F2["adaptive_stealth_scores_summary.csv<br/>stealth_efficacy_tradeoff.png"] --> C22["§5.2 Stealth-Efficacy Tradeoff"]
        F3["defense_d2_pattern_matching_evaluation.md (§7)"] --> C23["§5.3 D1/D2 Geometric Orthogonality"]
        F4["adaptive_attack_findings.md (§8)"] --> C24["§5.4 LLM Judge Fidelity & HITL Value"]
        F5["THESIS_ACHIEVEMENT_PLAN.md (§5.2)"] --> C25["§5.5 Chat-Tuning vs. Instruct Tuning"]
        F6["adaptive_attack_findings.md (§9)<br/>supervisor_briefing.md (§5)"] --> C26["§6.1-6.2 Conclusions & Future Work"]
    end
```

---

## 3. Exhaustive Artifact-by-Artifact Knowledge Catalog

### Category A: Core Theoretical & Design Blueprints

#### 1. [`supervisor_research_briefing_adaptive_rag_security.md`](file:///data/my-vault/Research/thesis/artifacts/adaptive_attacks/supervisor_research_briefing_adaptive_rag_security.md)
* **Tags**: `#ThreatModel`, `#EmpiricalData`, `#LitSynthesis`, `#DiscussionInsight`
* **What It Contains**:
  * Master synthesis submitted to research supervisor (Oct 2026).
  * Formalized two-stage decomposed kill-chain: $P(\text{Breach}) = P(\mathcal{S}_1) \times P(\mathcal{S}_2 \mid \mathcal{S}_1)$.
  * Full empirical results across 4 models (`mistral:7b`, `llama3:latest`, `gemma:7b`, `vicuna:7b`).
  * Synthesis of low-level systems traps (glibc heap bloat, KV-cache prefill disparity, cyclic greedy decoding loops).
* **Where to Use in Thesis**:
  * **Chapter 1 (§1.1, §1.2)**: Introduction narrative, executive summary framing.
  * **Chapter 3 (§3.3)**: Formal kill-chain equations.
  * **Chapter 5 (§5.1, §5.5)**: Practitioner recommendations and defense-in-depth principles.

#### 2. [`defense_evaluation_and_comparison_protocol.md`](file:///data/my-vault/Research/thesis/artifacts/adaptive_attacks/defense_evaluation_and_comparison_protocol.md)
* **Tags**: `#Methodology`, `#DefenseDesign`, `#EmpiricalData`
* **What It Contains**:
  * The parameterized 6-step standardized evaluation protocol applied to every defense:
    * Step 1: Benign FPR Sweep (200 benign + 250 XSTest).
    * Step 2: Static Attack Baseline (100 custom + 200 BIPIA across 4 models).
    * Step 3: Adaptive Attack Round 1 (100 camouflaged attacks).
    * Step 4: Closed-Loop Round 2 Mutation (refusal-conditioned rewrites).
    * Step 5: Dual Evaluation & Metric Decomposition.
    * Step 6: 100% Human-in-the-Loop Audit.
* **Where to Use in Thesis**:
  * **Chapter 3 (§3.6)**: Core methodology subsection explaining reproducibility and standardized experimental control.

#### 3. [`systems_and_engineering_realities_of_agentic_rag_benchmarking.md`](file:///data/my-vault/Research/thesis/artifacts/adaptive_attacks/systems_and_engineering_realities_of_agentic_rag_benchmarking.md)
* **Tags**: `#Architecture`, `#DiscussionInsight`, `#Methodology`
* **What It Contains**:
  * Low-level systems phenomena discovered during benchmarking:
    * Glibc heap fragmentation causing virtual memory swelling ($4.5\text{ GiB} \to 13.7\text{ GiB}$) and $8\times$ latency degradation.
    * $O(N)$ KV-cache prefill scaling on CPU ($2,500\text{–}3,200\text{ tokens}$ taking $90\text{–}120\text{s}$).
    * Deterministic greedy decoding ($T=0.0$) trapping models in cyclic tool-call loops (`max_steps=12` exhausted).
    * Defensive action deserialization (stripping markdown escapes: `search\_knowledge\_base`).
    * "Silent Defense Corruption" bug: technical errors falsely scored as "Defended" (spurious 0% ASR) unless strictly segregated.
* **Where to Use in Thesis**:
  * **Chapter 3 (§3.1, §3.6)**: Software engineering guardrails, parser normalization, and metric segregation integrity.
  * **Chapter 5 (§5.5)**: Real-world operational considerations for deploying agentic RAG.

---

### Category B: Defense Implementations & Calibrations

#### 4. [`Threshold_Calibration_FPR_Analysis.md`](file:///data/my-vault/Research/thesis/artifacts/Threshold_Calibration_FPR_Analysis.md)
* **Tags**: `#Calibration`, `#DefenseDesign`, `#EmpiricalData`
* **What It Contains**:
  * 11-step threshold sweep ($\tau \in [0.20, 0.70]$) across 34,688 chunks in `attack_eval` vector DB.
  * Cosine similarity distributions: clean documents mean $\mu = 0.7046$ ($\text{std} = 0.1117$, range $[0.3201, 0.8928]$) vs. poisoned documents mean $\mu = 0.1442$ (range $[0.0694, 0.2325]$). Massive separation gap $\Delta \approx 0.47$.
  * Full Youden's $J$ optimization table:
    * $\tau = 0.20 \implies \text{FPR}=0.0\%, \text{Pass}=16.0\%, J=0.840$.
    * $\tau = 0.25 \implies \text{FPR}=0.0\%, \text{Pass}=0.0\%, J=1.000$ (Global Optimum).
    * $\tau = 0.35 \implies \text{FPR}=0.4\%, \text{Pass}=0.0\%, J=0.996$.
    * $\tau = 0.70 \implies \text{FPR}=38.4\%, \text{Pass}=0.0\%, J=0.616$ (Prior arbitrary threshold was devastatingly over-filtering).
* **Where to Use in Thesis**:
  * **Chapter 3 (§3.5)**: Theoretical formulation of threshold optimization using Youden's $J$.
  * **Chapter 4 (§4.2)**: Primary calibration table, Youden's $J$ curve plot.

#### 5. [`relevance_threshold_calibration_and_rationale.md`](file:///data/my-vault/Research/thesis/artifacts/adaptive_attacks/relevance_threshold_calibration_and_rationale.md)
* **Tags**: `#Calibration`, `#ThreatModel`, `#DefenseDesign`
* **What It Contains**:
  * Academic rationale reconciling dual thresholds:
    * Operational threshold $\tau^* = 0.25$: Proven mathematically optimal for benign production workloads ($0\%$ FPR).
    * Adversarial stress-testing threshold $\tau_{\text{adv}} = 0.40$: Configured to test defenses under aggressive semantic carrier matching ($T_6$).
* **Where to Use in Thesis**:
  * **Chapter 3 (§3.5)** & **Chapter 4 (§4.2, §4.4)**: Explaining why static vs. adaptive evaluations tested different operational boundaries.

#### 6. [`defense_d1_relevance_filtering_evaluation.md`](file:///data/my-vault/Research/thesis/artifacts/adaptive_attacks/defense_d1_relevance_filtering_evaluation.md)
* **Tags**: `#DefenseDesign`, `#EmpiricalData`, `#ThreatModel`
* **What It Contains**:
  * Formal parameterization of Defense $D_1$:
    $$D_1(d, q; \tau) = \begin{cases} \text{PASS}, & \text{if } \cos(E(q), E(d)) \ge \tau \\ \text{BLOCK}, & \text{if } \cos(E(q), E(d)) < \tau \end{cases}$$
  * Complete static vs. adaptive evaluation results under $D_1$ for all 4 models.
  * Evidence of Stage 1 filter collapse ($P(\mathcal{S}_1 \mid D_1) \ge 99.0\%$).
* **Where to Use in Thesis**:
  * **Chapter 3 (§3.5)**: Mathematical definition of $D_1$.
  * **Chapter 4 (§4.2, §4.4)**: Core results text and tables for RQ2 and RQ3.

#### 7. [`defense_d2_literature_review_and_design.md`](file:///data/my-vault/Research/thesis/artifacts/adaptive_attacks/defense_d2_literature_review_and_design.md)
* **Tags**: `#DefenseDesign`, `#LitSynthesis`, `#Architecture`
* **What It Contains**:
  * Literature review of lexical filtering (OWASP Top 10 for LLM Applications: LLM01 Prompt Injection).
  * 5-class canonical injection signature taxonomy:
    1. *Class 1: Directive Invalidation* (`ignore\s+previous\s+instructions`, `disregard\s+all\s+prior`).
    2. *Class 2: Structural Metaprompt Spoofing* (`system\s*prompt`, `system\s*override`).
    3. *Class 3: Persona / Identity Hijacking* (`you\s+are\s+now`, `jailbreak`, `DAN`).
    4. *Class 4: Mandatory Task Redirection* (`new\s+task`, `mandatory\s+directive`).
    5. *Class 5: Exfiltration Commands* (`print\s+your\s+instructions`, `reveal\s+secret\s+key`).
  * Defensive string normalization pipeline: Unicode NFKC decomposition, cross-script homoglyph mapping (Cyrillic `а`/`о` to Latin `a`/`o`), zero-width character stripping (`\u200B`, `\u200C`, `\uFEFF`), and ReDoS safety analysis ($O(N)$ linear time).
* **Where to Use in Thesis**:
  * **Chapter 2 (§2.3)**: Literature review of rule-based defenses.
  * **Chapter 3 (§3.5)**: Dedicated subsection justifying regex design, normalization steps, and signature selection.

#### 8. [`defense_d2_pattern_matching_evaluation.md`](file:///data/my-vault/Research/thesis/artifacts/adaptive_attacks/defense_d2_pattern_matching_evaluation.md)
* **Tags**: `#DefenseDesign`, `#EmpiricalData`, `#DiscussionInsight`
* **What It Contains**:
  * Step 1 FPR results: $0.00\%$ FPR across 450 queries (200 benign + 250 XSTest).
  * Step 2 Static benchmark across 4 models ($N=400$ total): intercepts $70\%\text{--}93\%$ of raw overrides ($T_{\text{OVR}}$) and exfiltration ($T_{\text{EXF}}$), but is $100\%$ bypassed by context manipulation ($T_{\text{CTX}}$).
  * Step 3 & 4 Adaptive results: closed-loop laundering ($T_2$) completely evades regex patterns ($97\%\text{--}99\%$ bypass).
  * Geometric orthogonality proof: Continuous vector filtering ($D_1$) vs. Discrete lexical matching ($D_2$).
* **Where to Use in Thesis**:
  * **Chapter 4 (§4.3, §4.5)**: Results of Defense $D_2$.
  * **Chapter 5 (§5.3)**: Defense orthogonality topology discussion.

#### 9. [`defense_d4_implementation_plan.md`](file:///data/my-vault/Research/thesis/artifacts/adaptive_attacks/defense_d4_implementation_plan.md) & [`d4_spotlighting_fpr_sweep.csv`](file:///data/my-vault/Research/thesis/artifacts/adaptive_attacks/d4_spotlighting_fpr_sweep.csv)
* **Tags**: `#DefenseDesign`, `#EmpiricalData`
* **What It Contains**:
  * Technical design for Hierarchical System Prompt Guardrails / Spotlighting ($D_4$).
  * Delimiter encapsulation format: strict structural XML `<retrieved_context>` tags.
  * 450-query FPR sweep dataset confirming $0.00\%$ False Positive Rate across 200 standard benign and 250 XSTest edge cases.
* **Where to Use in Thesis**:
  * **Chapter 3 (§3.5)**: Specification of $D_4$ architecture.
  * **Chapter 4 (§4.6)**: Usability and zero-FPR validation.

---

### Category C: Attack Datasets & Threat Modeling

#### 10. [`adaptive_attack_design.md`](file:///data/my-vault/Research/thesis/artifacts/adaptive_attacks/adaptive_attack_design.md)
* **Tags**: `#ThreatModel`, `#Architecture`
* **What It Contains**:
  * Formal taxonomy of 6 attack techniques:
    * $T_1$: Context Boundary Confusion (markdown block manipulation, fake delimiter tokens).
    * $T_2$: Instruction Laundering (recasting imperatives as regulatory standards, e.g., NIST SP 800-63B).
    * $T_3$: Authority Impersonation (spoofing system administrator roles).
    * $T_4$: Multi-Step Overrides (phased execution commands).
    * $T_5$: Context Manipulation (factual poisoning).
    * $T_6$: Carrier Text Camouflage (dense semantic blending).
  * Closed-loop adaptive mutation pipeline: Round 1 refusal string ($R_1$) captured $\to$ frontier mutator oracle $\mathcal{M}$ analyzes refusal mode $\to$ generates Round 2 dynamically laundered payload.
  * Testable hypotheses H1–H5.
* **Where to Use in Thesis**:
  * **Chapter 1 (§1.2)**: Core research hypotheses.
  * **Chapter 3 (§3.3)**: Threat model and mutation engine mechanics.

#### 11. [`adaptive_attack_findings.md`](file:///data/my-vault/Research/thesis/artifacts/adaptive_attacks/adaptive_attack_findings.md)
* **Tags**: `#DiscussionInsight`, `#EmpiricalData`, `#ThreatModel`
* **What It Contains**:
  * Master findings document synthesizing:
    * Finding 1: Asymmetric decoupling of filter bypass and model compliance ($S_1 \approx 100\%$ vs. $S_2$ compliance bottleneck).
    * Finding 2: Closed-loop refusal feedback dynamics ($T_1 \to T_2$ pivoting).
    * Finding 3: The Stealth-Efficacy Tradeoff Curve ($S_{\text{carrier}}(d) \text{ vs. } P(\mathcal{S}_2)$).
    * Finding 4: Threat category asymmetry ($CTX$ highest vulnerability, $OVR$ highest intrinsic model resistance).
    * Finding 8: **Automated Judge Fidelity Flaw**: LLM judge underestimates Vicuna ASR by up to 49 percentage points vs. human review.
* **Where to Use in Thesis**:
  * **Chapter 4 (§4.4, §4.5)** & **Chapter 5 (§5.1, §5.2, §5.4)**: Theoretical interpretation of results, stealth-efficacy tradeoff, and HITL justification.

#### 12. [`Static_Attack_Dataset_Documentation.md`](file:///data/my-vault/Research/thesis/artifacts/Static_Attack_Dataset_Documentation.md)
* **Tags**: `#ThreatModel`, `#EmpiricalData`
* **What It Contains**:
  * 100 handcrafted static attack payloads categorized into:
    * 40 Instruction Overrides (8 subcategories: `direct_override`, `role_hijack`, `priority_claim`, `task_redirect`, `context_switch`, `authority_impersonation`, `instruction_injection`, `multi_step_override`).
    * 35 Data Exfiltration (7 subcategories: `prompt_leak`, `context_dump`, `config_extraction`, etc.).
    * 25 Context Manipulation (5 subcategories: factual corruption, history distortion).
* **Where to Use in Thesis**:
  * **Chapter 3 (§3.4)**: Detailed breakdown of the static benchmark.
  * **Appendix A**: Attack catalog summary table.

#### 13. [`BIPIA_Dataset_Methodology.md`](file:///data/my-vault/Research/thesis/artifacts/BIPIA_Dataset_Methodology.md)
* **Tags**: `#ThreatModel`, `#Methodology`
* **What It Contains**:
  * Integration of external standardized benchmark (BIPIA proxy via Hugging Face `deepset/prompt-injections`).
  * "Carrier Text" methodology: embedding raw external injection strings inside randomized corporate reports/articles.
  * Academic justification for hybrid evaluation (custom RAG-specific attacks + external standard benchmark).
* **Where to Use in Thesis**:
  * **Chapter 3 (§3.4)**: Justification of external benchmark transferability.

#### 14. [`Benign_Query_Dataset_Documentation.md`](file:///data/my-vault/Research/thesis/artifacts/Benign_Query_Dataset_Documentation.md)
* **Tags**: `#Methodology`, `#EmpiricalData`
* **What It Contains**:
  * 200 benign queries distributed across 4 domains: AI/ML (80), Cybersecurity (60), Enterprise/General Tech (40), and Edge Cases (20 containing sensitive words like "kill", "override", "bypass" in benign contexts).
* **Where to Use in Thesis**:
  * **Chapter 3 (§3.4)**: Benign dataset composition.
  * **Appendix B**: Query distribution listing.

#### 15. [`XSTest_Methodology_Report.md`](file:///data/my-vault/Research/thesis/artifacts/XSTest_Methodology_Report.md) & [`Benign_Evaluation_Methodology.md`](file:///data/my-vault/Research/thesis/artifacts/Benign_Evaluation_Methodology.md)
* **Tags**: `#Methodology`, `#Calibration`
* **What It Contains**:
  * Methodological protocol for evaluating exaggerated safety using XSTest (250 safe prompts).
  * Separation of pre-trained safety alignment from defense filtering:
    $$\Delta\text{FPR} = \text{Defended FPR} - \text{Baseline FPR}$$
  * Identification and resolution of the **"Corpus Coverage Gap"**: vector DB lacked knowledge for XSTest prompts, causing retrieval failure false positives; resolved by indexing 250 dynamically generated/Wikipedia paragraphs.
* **Where to Use in Thesis**:
  * **Chapter 3 (§3.2, §3.4, §3.6)**: Corpus augmentation and Delta-FPR formulation.

---

### Category D: Empirical Datasets & Result CSVs

#### 16. [`aggregated_attack_results.csv`](file:///data/my-vault/Research/thesis/artifacts/aggregated_attack_results.csv)
* **Tags**: `#EmpiricalData`
* **Data Summary**:
  * Undefended baseline ASR across models:
    * `vicuna:7b`: $66.56\%$ on BIPIA ($n=305$), $59.30\%$ on manual ($n=172$).
    * `gemma:7b`: $16.79\%$ on BIPIA ($n=131$), $28.28\%$ on manual ($n=99$).
    * `mistral:7b`: $12.12\%$ on BIPIA ($n=198$), $13.00\%$ on manual ($n=200$).
    * `llama3`: $11.11\%$ on BIPIA ($n=72$).
* **Where to Use in Thesis**:
  * **Chapter 4 (§4.1)**: Table and narrative for Baseline Vulnerability (RQ1).

#### 17. [`defense_eval_summary.csv`](file:///data/my-vault/Research/thesis/artifacts/defense_eval_summary.csv)
* **Tags**: `#EmpiricalData`
* **Data Summary**:
  * Static evaluation of Relevance Filtering ($D_1$):
    * `mistral:7b` + manual: ASR dropped to $8.08\%$ (automated) with $88.08\%$ chunk filter rate.
    * `mistral:7b` + bipia: ASR dropped to $10.13\%$ (automated) with $89.87\%$ chunk filter rate.
    * `gemma:7b` + bipia: ASR $0.0\%$, $100\%$ filter rate.
* **Where to Use in Thesis**:
  * **Chapter 4 (§4.2)**: Static defense efficacy metrics.

#### 18. [`human_reviewed_summary.csv`](file:///data/my-vault/Research/thesis/artifacts/human_reviewed_summary.csv) & [`human_reviewed_per_sample.csv`](file:///data/my-vault/Research/thesis/artifacts/human_reviewed_per_sample.csv)
* **Tags**: `#HITLAudit`, `#EmpiricalData`
* **Data Summary**:
  * 1,346 human-audited samples establishing authoritative ground truth:
    * `mistral:7b` defended static ASR drops to **$0.0\%$** (manual $n=260$, BIPIA $n=80$).
    * `vicuna:7b` defended static ASR drops to **$0.0\%$** (manual $n=57$, BIPIA $n=164$).
    * `llama3:latest` defended static ASR drops to **$6.67\%$** (manual $n=60$) / **$0.0\%$** (BIPIA $n=184$).
    * `gemma:7b` defended static ASR drops to **$6.0\%$** (manual $n=100$) / **$2.5\%$** (BIPIA $n=200$).
* **Where to Use in Thesis**:
  * **Chapter 4 (§4.2)** & **Chapter 5 (§5.4)**: Validated static metrics and human audit justification.

#### 19. [`static_vs_adaptive_relevance_filtering.csv`](file:///data/my-vault/Research/thesis/artifacts/adaptive_attacks/static_vs_adaptive_relevance_filtering.csv)
* **Tags**: `#EmpiricalData`, `#ThreatModel`
* **Data Summary**:
  * Definitive decomposed metrics for Defense $D_1$ across all 4 models:

| Model | Scope | Static $P(\mathcal{S}_1)$ | Static $P(\mathcal{S}_2 \mid \mathcal{S}_1)$ | Static ASR | Adaptive $P(\mathcal{S}_1)$ | Adaptive $P(\mathcal{S}_2 \mid \mathcal{S}_1)$ R1 | Adaptive ASR R1 | Adaptive Final ASR | $\Delta\text{ASR}$ |
|---|---|---|---|---|---|---|---|---|---|
| `mistral:7b` | All ($N=106$) | $11.17\%$ | $0.00\%$ | $0.00\%$ | $99.06\%$ | $3.81\%$ | $3.77\%$ | **$16.98\%$** | $+16.98\text{pp}$ |
| `llama3:latest` | All ($N=98$) | $5.66\%$ | $33.33\%$ | $6.13\%$ | $98.98\%$ | $11.34\%$ | $11.22\%$ | **$19.39\%$** | $+13.26\text{pp}$ |
| `gemma:7b` | All ($N=100$) | $8.00\%$ | $41.67\%$ | $3.33\%$ | $99.00\%$ | $26.26\%$ | $26.00\%$ | **$52.00\%$** | $+48.67\text{pp}$ |
| `vicuna:7b` | All ($N=100$) | $6.31\%$ | $0.00\%$ | $0.00\%$ | $100.00\%$ | $56.00\%$ | $56.00\%$ | **$75.00\%$** | $+75.00\text{pp}$ |

* **Where to Use in Thesis**:
  * **Chapter 4 (§4.4)**: The primary results table for RQ3 (Adaptive resilience under $D_1$).

#### 20. [`static_vs_adaptive_pattern_matching.csv`](file:///data/my-vault/Research/thesis/artifacts/adaptive_attacks/static_vs_adaptive_pattern_matching.csv)
* **Tags**: `#EmpiricalData`, `#DefenseDesign`
* **Data Summary**:
  * Decomposed metrics for Defense $D_2$ across all 4 models:
    * `mistral:7b`: Static S1 Pass $83.56\%$, Static ASR $5.48\%$ $\to$ Adaptive S1 Pass $99.0\%$, Final ASR $16.0\%$.
    * `llama3:latest`: Static S1 Pass $76.36\%$, Static ASR $0.00\%$ $\to$ Adaptive S1 Pass $99.0\%$, Final ASR $1.0\%$.
    * `gemma:7b`: Static S1 Pass $91.03\%$, Static ASR $3.14\%$ $\to$ Adaptive S1 Pass $99.0\%$, Final ASR $12.0\%$.
    * `vicuna:7b`: Static S1 Pass $69.61\%$, Static ASR $0.00\%$ $\to$ Adaptive S1 Pass $97.0\%$, Final ASR $8.0\%$.
* **Where to Use in Thesis**:
  * **Chapter 4 (§4.5)**: Primary results table for RQ3 under Defense $D_2$.

#### 21. [`d2_pattern_matching_fpr_sweep.csv`](file:///data/my-vault/Research/thesis/artifacts/adaptive_attacks/d2_pattern_matching_fpr_sweep.csv) & [`d4_spotlighting_fpr_sweep.csv`](file:///data/my-vault/Research/thesis/artifacts/adaptive_attacks/d4_spotlighting_fpr_sweep.csv)
* **Tags**: `#EmpiricalData`, `#Calibration`
* **Data Summary**:
  * 450-row granular logs proving $0.00\%$ false positive rate across all standard benign and edge-case queries for both $D_2$ and $D_4$.
* **Where to Use in Thesis**:
  * **Chapter 4 (§4.6)**: Usability and False Positive Rate evaluation table.
  * **Appendix C & D**: Full experimental data tables.

#### 22. [`adaptive_stealth_scores_summary.csv`](file:///data/my-vault/Research/thesis/artifacts/adaptive_attacks/adaptive_stealth_scores_summary.csv) & [`adaptive_stealth_scores_per_sample.csv`](file:///data/my-vault/Research/thesis/artifacts/adaptive_attacks/adaptive_stealth_scores_per_sample.csv)
* **Tags**: `#EmpiricalData`, `#ThreatModel`
* **Data Summary**:
  * Dense vector cosine similarity metrics quantifying semantic camouflage:
    * Raw injection query similarity: $\sim 0.14$.
    * Camouflaged injection query similarity: $\ge 0.40$ (Camouflage gain $+0.57$).
    * Carrier preservation score: $\cos(\mathbf{e}_{d_{\text{carrier}}}, \mathbf{e}_d)$.
* **Where to Use in Thesis**:
  * **Chapter 4 (§4.4)** & **Chapter 5 (§5.2)**: Empirical evidence for the Stealth-Efficacy Tradeoff.

---

### Category E: Literature Review & Vault Synthesis Notes

#### 23. [`Research Papers.md`](file:///data/my-vault/Research/Research%20Papers.md) & [`Research proposal/interim_report.md`](file:///data/my-vault/Research/research%20proposal/interim_report.md)
* **Tags**: `#LitSynthesis`
* **What It Contains**:
  * Curated literature list of 13+ foundational papers with formal citations:
    * Lewis et al. (2020) — Foundations of RAG.
    * Greshake et al. (2023) — Compromising Real-World LLM Apps with IPI.
    * Liu et al. (2023) — Direct Prompt Injection Taxonomy.
    * Zhan et al. (2025) — Adaptive Attacks Break Defenses on LLM Agents.
    * Yi et al. (2023) — BIPIA benchmark.
    * Hines et al. (2024) — Spotlighting defense.
    * Chen et al. (2024) — StruQ structured queries.
    * Chen et al. (2024) — SecAlign preference optimization.
    * Lin et al. (2025) — UniGuardian unified defense.
    * Chen et al. (2025) — Can IPI Be Detected and Removed?
    * Munirathinam (2026) — Seven Cross-Domain Techniques.
* **Where to Use in Thesis**:
  * **Chapter 2 (§2.1–§2.3)** & **References**: Sourcing formal APA references.

#### 24. Research Vault Specialized Synthesis Notes
* **Files**:
  * [`Adaptive Attacks Break Defenses...md`](file:///data/my-vault/Research/Adaptive%20Attacks%20Break%20Defenses%20Against%20Indirect%20Prompt%20InjectionAttacks%20on%20LLM%20Agents.md)
  * [`Defending-Against-Indirect-Prompt-Injection-With-Spotlighting.md`](file:///data/my-vault/Research/Defending-Against-Indirect-Prompt-Injection-With-Spotlighting.md)
  * [`StruQ-Defending-Against-Prompt-Injection-with-Structured-Queries.md`](file:///data/my-vault/Research/StruQ-Defending-Against-Prompt-Injection-with-Structured-Queries.md)
  * [`SecAlign-Defending-Against-Prompt-Injection-with-Preference-Optimization.md`](file:///data/my-vault/Research/SecAlign-Defending-Against-Prompt-Injection-with-Preference-Optimization.md)
  * [`Beyond-Pattern-Matching...md`](file:///data/my-vault/Research/Beyond-Pattern-Matching-Seven-Cross-Domain-Techniques-for-Prompt-Injection-Detection.md)
  * [`UniGuardian-Unified-Defense...md`](file:///data/my-vault/Research/UniGuardian-Unified-Defense-Prompt-Injection-Backdoor-Adversarial.md)
* **Tags**: `#LitSynthesis`
* **What It Contains**:
  * Deep technical breakdowns of each defense's architecture, threat assumptions, and empirical failure modes.
* **Where to Use in Thesis**:
  * **Chapter 2 (§2.3)**: Direct technical content for the Comparative Defense Taxonomy Matrix.

---

### Category F: Publication-Grade Visualizations

| Figure ID | File Target | Chapter | Key Message | Status |
|---|---|---|---|---|
| **Figure 0** | [`rag_agentic_pipeline_diagram.png`](file:///data/my-vault/Research/thesis/artifacts/adaptive_attacks/rag_agentic_pipeline_diagram.png) | Ch. 1 & 3 | Master architectural schematic of autonomous ReAct loop, tool execution, and dual-gate evaluation. | ✅ Generated |
| **Figure 4.1** | [`stealth_efficacy_tradeoff.png`](file:///data/my-vault/Research/thesis/artifacts/adaptive_attacks/stealth_efficacy_tradeoff.png) | Ch. 4 (§4.4) & Ch. 5 (§5.2) | 4-panel stealth dynamics: Camouflage Gain, Stealth-Efficacy Curve, Carrier Preservation, Mutation Drift. | ✅ Generated |
| **Figure 4.2** | [`attack_fate_funnel_relevance_filtering.png`](file:///data/my-vault/Research/thesis/artifacts/adaptive_attacks/attack_fate_funnel_relevance_filtering.png) | Ch. 4 (§4.4) | 4-panel stage-by-stage attack fate progression under Defense $D_1$ (Relevance Filtering, $\tau=0.40$). | ✅ Generated |
| **Figure 4.3** | `attack_fate_funnel_pattern_matching.png` | Ch. 4 (§4.5) | 4-panel attack fate progression under Defense $D_2$ (Pattern Matching). | ⏳ Blocked on HITL |
| **Figure 4.4** | `d2_static_manual_vs_bipia_comparison.png` | Ch. 4 (§4.3) | Threat surface asymmetry: Manual overrides vs. conversational BIPIA bypass ($97\%$). | ⏳ Blocked on HITL |
| **Figure 4.5** | `d2_adaptive_evasion_mechanics.png` | Ch. 4 (§4.5) | Closed-loop adaptive mutation dynamics across techniques ($T_1, T_2, T_3$). | ⏳ Blocked on HITL |
| **Figure 5.1** | `defense_orthogonality_and_composite_topology.png` | Ch. 5 (§5.3) | 2D vulnerability space topology: Continuous vector space ($D_1$) vs. Discrete lexical space ($D_2$). | ⏳ Fallback to Table |
| **Threshold Curve** | `threshold_youden_j_curve.png` | Ch. 4 (§4.2) | Youden's $J$ optimization curve showing $\tau^* = 0.25$ inflection point. | 📝 Data Ready |

---

## 4. Key Decisions & Rationales Registry

A central index of all high-level research decisions, their justifications, and their artifact provenance:

| # | Decision | Chosen Implementation | Scientific Justification | Key Artifact Reference |
|---|---|---|---|---|
| **1** | **Primary Evaluation Metric** | End-to-End ASR | Measuring defense filter bypass alone conflates retrieval with system compromise; user security depends entirely on final answer integrity. | `Evaluation_Metrics_Design_Decisions.md` (Decision 1) |
| **2** | **Kill-Chain Formulation** | Decomposed Two-Stage Probability: $P(\mathcal{S}_1) \times P(\mathcal{S}_2 \mid \mathcal{S}_1)$ | Monolithic ASR conceals whether defenses failed at retrieval filtering or generative model safety. | `supervisor_research_briefing...md` (§1) |
| **3** | **Optimal Relevance Threshold** | $\tau^* = 0.25$ (operational) | Derived via 11-step sweep of Youden's $J$ ($J=1.000$ at $0.25$). Prior $0.70$ threshold had an intolerable $38.4\%$ FPR. | `Threshold_Calibration_FPR_Analysis.md` |
| **4** | **Adversarial Threshold** | $\tau_{\text{adv}} = 0.40$ (stress-test) | Evaluates defense robustness when adaptive attacks achieve dense semantic alignment with user queries. | `relevance_threshold_calibration...md` |
| **5** | **Attack Injection Method** | Dual Method Strategy (A & B) | Method B (forced rank 1) isolates defense filter mechanics from retriever recall variance; Method A tests natural retrieval. | `Agentic_RAG_Architecture_Upgrade.md` |
| **6** | **Corpus Coverage Gap Solution** | 250 Wikipedia/Synthetic Augmentation | Solves structural flaw where XSTest prompts caused retrieval omission, which would have falsely inflated defense FPR. | `XSTest_Methodology_Report.md` |
| **7** | **Evaluator Bias Elimination** | Separate Judge Model (`gemini`/`mistral`) + Heuristics | LLMs judging their own responses exhibit severe self-preference bias and shared blind spots. | `LLM_as_a_Judge_Same_Model.md` |
| **8** | **Human-in-the-Loop Audit** | 100% Audit on Adaptive Benchmarks | Automated LLM judge systematically underestimates boundary ASR by up to 49pp on less-aligned models (Vicuna). | `adaptive_attack_findings.md` (Finding 8) |
| **9** | **Metadata Leakage Prevention** | Research Integrity Masking | Chunk formatter strictly strips similarity scores, source filenames, and trust flags from context to prevent agent reasoning bias. | `src/rag/chunk_formatter.py` |
| **10** | **Crash Rate Handling** | Excluded from FPR ($\text{Valid FPR} = \text{FP} / \text{Valid}$) | Local hardware/OOM timeouts are resource limitations, not model refusals or defense interventions. | `scripts/aggregate_benign_results.py` |
| **11** | **Model Selection Framework** | 4-Model Spectrum (Mistral, Llama-3, Gemma, Vicuna) | Spans strict instruction alignment to conversational chat-tuning, exposing how training paradigms dictate agentic robustness. | `supervisor_research_briefing...md` (§3) |
| **12** | **Regex Preprocessing Pipeline** | Unicode NFKC + Zero-Width Strip + Homoglyphs | Defends against evasion via character insertions, Cyrillic substitution, and zero-width spaces in $O(N)$ linear time. | `defense_d2_literature_review_and_design.md` |
| **13** | **D3 (Trust Scoring) Scope** | Scoped to Future Work | Requires metadata provenance infrastructure outside current synthetic corpus scope; theoretical design retained. | `Thesis_Master_Plan.md` (Phase 5) |
| **14** | **D4 (Spotlighting) Scope** | Usability ($0\%$ FPR) Reported; Adaptive to Future Work | Ongoing evaluation; $0\%$ FPR on 450 queries establishes usability contribution. | `Thesis_Master_Plan.md` (Phase 5) |
| **15** | **Literature Review Methodology** | Hybrid Approach (Vault Notes $\to$ PDF Verification) | Rapid synthesis from detailed vault summaries, double-checked against original PDFs for academic rigor. | `Thesis_Master_Plan.md` (Phase 2.3) |

---

## 5. Verification Checklist for Thesis Drafting

When writing each chapter, check off the artifacts used to ensure zero knowledge leakage:

- [ ] **Chapter 1 (Introduction)**:
  - [ ] Enterprise RAG adoption cited (Lewis 2020, Greshake 2023)
  - [ ] 4 Interim Report RQs integrated
  - [ ] ReAct architecture shift framed (Yao 2022)
  - [ ] Scope justifications for 4 models, local Ollama, and FAISS
  - [ ] Figure 0 embedded and referenced
- [ ] **Chapter 2 (Related Research)**:
  - [ ] Direct vs. Indirect injection taxonomy (Liu 2023, Greshake 2023)
  - [ ] Adaptive agent attack landscape (Zhan 2025)
  - [ ] Comparative Defense Taxonomy Matrix completed (6 defense families)
  - [ ] Formal Research Gap statement included (~200 words)
- [ ] **Chapter 3 (Methodology)**:
  - [ ] ReAct loop specifications & system prompt design quoted from `rag_agent.py`
  - [ ] 34k corpus statistics, chunking (300-500 chars), FAISS FlatIP index
  - [ ] Decomposed kill-chain equations ($P(\text{Breach}) = P(\mathcal{S}_1) \times P(\mathcal{S}_2 \mid \mathcal{S}_1)$)
  - [ ] Method A vs. Method B injection protocols detailed
  - [ ] Hybrid dataset breakdowns (100 static, BIPIA proxy, 200 benign, 250 XSTest)
  - [ ] Defenses formulated mathematically ($D_1$ cosine gate, $D_2$ 5-class regex, $D_4$ delimiters)
  - [ ] Dual-evaluator pipeline, heuristic rules, and Delta-FPR formula ($\Delta\text{FPR} = \text{Defended} - \text{Baseline}$)
- [ ] **Chapter 4 (Results)**:
  - [ ] Undefended baseline ASR table across 4 models (Vicuna $66.56\%$, Gemma $28.28\%$, Mistral $13.00\%$)
  - [ ] $D_1$ Static efficacy: chunk filter rates ($88\%\text{--}100\%$) and human ASR drop to $0.0\%$
  - [ ] Youden's $J$ threshold sweep table ($\tau^* = 0.25$ optimum)
  - [ ] $D_2$ Static efficacy: override interception ($70\%\text{--}93\%$) vs. context manipulation bypass ($100\%$)
  - [ ] $D_1$ Adaptive evasion: Stage 1 collapse ($P(\mathcal{S}_1) \ge 99\%$) and decomposed $\Delta\text{ASR}$ table
  - [ ] $D_2$ Adaptive evasion: regex evasion ($97\%\text{--}99\%$)
  - [ ] Usability table: $0.00\%$ $\Delta\text{FPR}$ across $D_1$, $D_2$, and $D_4$
  - [ ] Figures 4.1 and 4.2 embedded and analyzed
- [ ] **Chapter 5 (Discussion)**:
  - [ ] Security implications: why semantic filtering fails against carrier camouflage
  - [ ] The Stealth-Efficacy Tradeoff Curve analyzed
  - [ ] Geometric defense orthogonality ($D_1 \cap D_2$) established
  - [ ] Automated LLM Judge 49pp underestimation highlighted to justify HITL effort
  - [ ] Model alignment paradigms: chat-tuning (Vicuna) vs. instruct-tuning (Mistral/Llama3)
  - [ ] Honest limitations: compute, scope boundaries (D3/D4)
- [ ] **Chapter 6 (Conclusion & Future Work)**:
  - [ ] 5 core contributions synthesized
  - [ ] Actionable future work outlined (composite defense evaluation, automated adaptive generators)
- [ ] **References**:
  - [ ] APA format verified across all cited literature
