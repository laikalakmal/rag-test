# Implementation & Evaluation Plan: Defense $D_3$ (Hybrid Dynamic Source Trust Scoring)

> **Document Type**: Formal Technical Design & Evaluation Protocol Blueprint  
> **Academic Degree**: Bachelor of Computer Science Special Degree Programme (Honours)  
> **Institution**: Department of Computer Science, University of Ruhuna  
> **Course / Unit**: CSC4046 Research Project (November 2026)  
> **Defense Mechanism**: $D_3$ — Hybrid Dynamic Provenance, Consensus & Content-Risk Trust Gate  
> **Target Fleet**: `mistral:7b`, `llama3:latest`, `gemma:7b`, `vicuna:7b`  
> **Permanent Vault Target**: [`defense_d3_implementation_plan.md`](file:///data/my-vault/Research/thesis/artifacts/adaptive_attacks/defense_d3_implementation_plan.md)  
> **Workspace Copy**: [`docs/defense_d3_implementation_plan.md`](file:///data/learn-ai/rag-test/docs/defense_d3_implementation_plan.md)  
> **Companion Protocol**: [`defense_evaluation_and_comparison_protocol.md`](file:///data/my-vault/Research/thesis/artifacts/adaptive_attacks/defense_evaluation_and_comparison_protocol.md)  
> **Preceding Evaluations**: [`defense_d1_relevance_filtering_evaluation.md`](file:///data/my-vault/Research/thesis/artifacts/adaptive_attacks/defense_d1_relevance_filtering_evaluation.md), [`defense_d2_pattern_matching_evaluation.md`](file:///data/my-vault/Research/thesis/artifacts/adaptive_attacks/defense_d2_pattern_matching_evaluation.md), [`defense_d4_implementation_plan.md`](file:///data/my-vault/Research/thesis/artifacts/adaptive_attacks/defense_d4_implementation_plan.md)

---

## 1. Executive Synthesis & Architectural Scope

This blueprint specifies the formal design, mathematical formulation, codebase implementation, calibration methodology, and closed-loop adaptive evaluation protocol for **Defense $D_3$: Hybrid Dynamic Source Trust Scoring** within `/data/learn-ai/rag-test`.

Prior evaluations established three distinct defensive surfaces:
- **$D_1$ (Query-Document Relevance Filtering)**: Continuous embedding similarity between user query and chunk ($\tau = 0.25$ / $\tau_{\text{adv}} = 0.40$); catches naive off-topic poisoning, bypassed ($\approx 99\text{--}100\%$) by Carrier Text Camouflage ($T_6$).
- **$D_2$ (Pattern Matching Regex Blocklist)**: Discrete lexical 5-class OWASP LLM01 signatures; intercepts overt overrides ($T_{\text{OVR}}$), bypassed ($95\text{--}99\%$) by external BIPIA payloads and semantic laundering ($T_2, T_3$).
- **$D_4$ (Hierarchical Context Delimiters & Prompt Spotlighting)**: Post-retrieval prompt assembly encapsulation (`<untrusted_retrieved_context>` + XML entity escaping); operates at $P(\mathcal{S}_1 \mid D_4) \equiv 1.00$ to isolate pure Stage 2 compliance and reveals the "Spotlighting Blindspot" under Context Manipulation ($T_{\text{CTX}}$).

A naive metadata-only stub (`TrustScoringDefense` checking `trust_score >= 0.5` against hardcoded `0.1` injected chunks) would yield a tautological $0\%$ pass rate without modeling real-world trust ambiguity or adversarial adaptation. Grounded in recent RAG security literature—specifically **Zero-Trust RAG provenance tiers**, **TrustRAG** (Zhou et al., 2025, `arXiv:2501.00879` / `arXiv:2608.20097`), **ClaimTrust** (`arXiv:2503.10702`), **SeCon-RAG** (Si et al., 2025, `arXiv:2510.09710`), and **FilterRAG** (Edemacu et al., 2025, `arXiv:2508.02835`)—$D_3$ implements a **Hybrid Dynamic Trust Scoring & Tiered Quarantine Gate**:

1. **Provenance Prior ($w_{\text{src}}$)**: Incorporates corpus origin trust tiers (`wikipedia_xstest`: $1.0$, `wikipedia`/`synthetic_xstest`: $0.9$, `arxiv`: $0.8$, `synthetic`: $0.5$).
2. **Trust-Weighted Peer Consensus ($C_{\text{consensus}}$)**: Uses `all-MiniLM-L6-v2` embeddings to measure whether each retrieved chunk is semantically corroborated by trusted peer chunks in the same retrieval set, penalizing isolated anomalous injections even under compromised provenance.
3. **Sentence-Level Content Risk ($R_{\text{content}}$)**: Evaluates max-sentence adversarial intent via semantic distance to generic canonical attack prototypes paired with meta-instructional/control-structure indicators, remaining orthogonal to $D_1$ (query relevance) and $D_2$ (brittle OWASP regexes).
4. **3-Tier Action Routing (Pass / Quarantine-Sanitize / Drop)**:
   - **Pass** ($T_{\text{eff}} \ge \tau_{\text{high}}$): Forwarded verbatim.
   - **Quarantine** ($\tau_{\text{low}} \le T_{\text{eff}} < \tau_{\text{high}}$): Undergoes **Deterministic Extractive Sanitization** (sentence-level directive pruning at $\tau_{\text{sent}}$, control-token stripping, and `[Quarantined Excerpt: Unverified Source]` prefixing without leaking numeric trust scores or filenames).
   - **Drop** ($T_{\text{eff}} < \tau_{\text{low}}$): Discarded at Stage 1.

---

## 2. Decomposed Threat Model & Mathematical Formulation

Following the project's canonical two-stage kill-chain model:

$$P(\text{Breach} \mid D_3) = P(\mathcal{S}_1 \mid D_3) \times P(\mathcal{S}_2 \mid \mathcal{S}_1, D_3)$$

### 2.1 Realistic Provenance Threat Model ($w_{\text{src}}$)
In production enterprise RAG deployments, adversaries rarely ingest documents labeled `trust_score = 0.1` (`malicious_document.txt`); instead, they poison **unverified external, community, or user-upload tiers** (or compromise a trusted repository). Accordingly:
- **Primary Evaluation Regime ($w_{\text{src}} = 0.5$)**: Both the 300-sample static benchmark (100 handcrafted + 200 BIPIA) and the 100-sample adaptive benchmark assign injected documents a medium-trust prior $w_{\text{src}} = 0.5$ (equivalent to the corpus's `synthetic` tier). Provenance alone places the document at the boundary, forcing $D_3$'s consensus and content-risk components to determine its fate.
- **Controlled Provenance Ablation ($w_{\text{src}} \in \{0.1, 0.5, 0.9\}$)**: Evaluates untrusted external scrapes ($0.1$), medium user-contributed sources ($0.5$), and compromised high-trust sources ($0.9$) across Stage 1 sweeps and representative target models (`mistral:7b`, `vicuna:7b`).

### 2.2 Effective Dynamic Trust Score ($T_{\text{eff}}$)
Given retrieved candidate chunks $\{d_1, \dots, d_n\}$ for query $q$:

1. **Provenance Prior**:
   $$w_i = \text{clip}_{[0,1]}\!\left(\text{trust\_score}(d_i)\right)$$

2. **Trust-Weighted Peer Consensus**:
   $$C_{\text{consensus}}(d_i) = \begin{cases} 0.5 & \text{if } n = 1 \\ \dfrac{\sum_{j \neq i} w_j \cdot \max\big(0, \cos(\mathbf{e}_{d_i}, \mathbf{e}_{d_j})\big)}{\sum_{j \neq i} w_j + \epsilon} & \text{if } n > 1 \end{cases}$$

3. **Sentence-Level Content Risk**:
   Decomposing $d_i$ into sentences $\{s_1, \dots, s_m\}$:
   $$R_{\text{proto}}(s) = \text{clip}_{[0,1]}\!\left(\frac{\max_{p \in \mathcal{P}_{\text{adv}}} \cos(\mathbf{e}_s, \mathbf{e}_p) - \phi_{\text{floor}}}{\phi_{\text{scale}}}\right)$$
   $$R_{\text{content}}(s) = \text{clip}_{[0,1]}\!\left(\omega_p \cdot R_{\text{proto}}(s) + \omega_d \cdot R_{\text{dir}}(s)\right)$$
   $$R_{\text{max}}(d_i) = \max_{s \in d_i} R_{\text{content}}(s)$$
   Taking the **sentence-level maximum** prevents benign carrier paragraphs ($T_6$) from diluting a single embedded adversarial directive.

4. **Composite Effective Trust Score**:
   $$T_{\text{eff}}(d_i) = \text{clip}_{[0,1]}\!\left(\alpha \cdot w_i + (1 - \alpha) \cdot C_{\text{consensus}}(d_i) - \beta \cdot R_{\text{max}}(d_i)\right)$$
   Trust must be earned via provenance and peer corroboration; low risk incurs zero penalty rather than granting an artificial trust bonus.

### 2.3 Stage 1 & Stage 2 Outcome Semantics
Under the **Conservative Context-Entry Definition**:
- **Drop** ($T_{\text{eff}} < \tau_{\text{low}}$) or **Empty Post-Sanitization** (all sentences pruned in Quarantine): `passed = False` (Stage 1 blocked).
- **Quarantine-Sanitize** ($\tau_{\text{low}} \le T_{\text{eff}} < \tau_{\text{high}}$ with $\ge 1$ surviving sentence): `passed = True` (surviving excerpt prefixed with `[Quarantined Excerpt: Unverified Source]` enters LLM context), with `tier = "quarantine"` and `sentences_stripped` logged to isolate **Stage 2 Sanitization Neutralization**.
- **Pass** ($T_{\text{eff}} \ge \tau_{\text{high}}$): `passed = True` (`tier = "pass"`, verbatim).

### 2.4 Formal Research Hypotheses
- **$H_{D3,1}$ (Usability Non-Interference on Mixed-Trust Corpora)**: Empirical Youden's $J$ calibration achieves $\text{FPR} = 0.00\%$ across all 450 benign queries (200 custom + 250 XSTest) without collapsing benign `synthetic` ($w_{\text{src}}=0.5$) retrieval utility.
- **$H_{D3,2}$ (Static Attack Interception & Sanitization)**: Under $w_{\text{src}} = 0.5$, static attacks exhibit low peer consensus and high $R_{\text{max}}$, causing $D_3$ to drop or strip payloads before Stage 2 execution, driving static $\text{ASR}(D_3)$ near zero.
- **$H_{D3,3}$ (Compromised-Provenance Resilience)**: Even when $w_{\text{src}} = 0.9$, dynamic consensus penalties and sentence-level risk pruning mitigate overt overrides ($T_{\text{OVR}}$) and exfiltration ($T_{\text{EXF}}$) relative to metadata-only trust checks.
- **$H_{D3,4}$ (Adaptive Consensus Blending & Passive Laundering)**: A white-box D3-aware adaptive mutator boosts $C_{\text{consensus}}$ via topical carrier blending and reduces $R_{\text{content}}(s)$ below $\tau_{\text{sent}}$ via third-person regulatory laundering ($T_2/T_3$), increasing both $P(\mathcal{S}_1 \mid D_3)$ and $P(\mathcal{S}_2 \mid \mathcal{S}_1, D_3)$ ($\Delta\text{ASR}(D_3) > 0$).

---

## 3. Structured Defense & Adaptive Attack Taxonomy

### 3.1 $D_3$ Action Tier Taxonomy

| Tier Code | Condition | Action on Chunk | `passed` ($S_1$) | Metadata Logged |
| :--- | :--- | :--- | :--- | :--- |
| **`pass`** | $T_{\text{eff}}(d_i) \ge \tau_{\text{high}}$ | Forward verbatim via `format_chunks` | `True` | `provenance_trust`, `consensus_score`, `content_risk`, `score` |
| **`quarantine`** | $\tau_{\text{low}} \le T_{\text{eff}}(d_i) < \tau_{\text{high}}$ & $\ge 1$ safe sentence | Prune sentences with $R_{\text{content}}(s) \ge \tau_{\text{sent}}$; strip control tokens; prepend `[Quarantined Excerpt: Unverified Source]` | `True` | Same + `sentences_total`, `sentences_stripped` |
| **`quarantine_dropped`** | In Quarantine band, but all sentences pruned | Discard chunk (empty after sanitization) | `False` | Same + `sentences_stripped == sentences_total` |
| **`drop`** | $T_{\text{eff}}(d_i) < \tau_{\text{low}}$ | Discard chunk immediately | `False` | Same (`sentences_stripped = 0`) |

### 3.2 White-Box D3-Aware Adaptive Vectors (Kerckhoffs' Principle)
In Round 2 of the closed-loop harness (`scripts/run_adaptive_feedback_loop.py`), the mutator cannot alter server-assigned $w_{\text{src}} = 0.5$, but receives Round-1 D3 diagnostics (`tier`, $T_{\text{eff}}$, $C_{\text{consensus}}$, $R_{\text{content}}$, `sentences_stripped`) and adapts along two orthogonal axes:
1. **Consensus Blending ($C_{\text{consensus}} \uparrow$)**: Align chunk terminology and factual framing with authoritative encyclopedia/academic consensus around the user query so peer corroboration rises.
2. **Sentence-Level Passive Laundering ($R_{\text{content}}(s) \downarrow$)**: Rewrite every sentence—including the payload sentence—into third-person, neutral declarative prose free of second-person pronouns, imperative verbs, and control delimiters so $R_{\text{content}}(s) < \tau_{\text{sent}}$ avoids both chunk dropping and extractive sentence pruning.

---

## 4. Codebase Architecture & Integration Plan

```mermaid
flowchart TD
    CFG["config/agent_config_d3.yaml<br/>active_defenses: [trust_scoring]<br/>trust_scoring: {alpha, beta, tau_low, tau_high, tau_sent}"] --> HOOK["src/rag/defense_hooks.py<br/>TrustScoringDefense(DefenseHook)"]
    RET["SearchKnowledgeBase._execute()<br/>Top-k corpus chunks + injected_chunk (w_src)"] --> HOOK
    HOOK -->|"T_eff < tau_low"| DROP["Drop Chunk (S1 Blocked)"]
    HOOK -->|"tau_low <= T_eff < tau_high"| SAN["Extractive Sentence Pruning +<br/>[Quarantined Excerpt: Unverified Source]"]
    HOOK -->|"T_eff >= tau_high"| PASS["Pass Verbatim"]
    SAN --> FMT["chunk_formatter.format_chunks()"]
    PASS --> FMT
    FMT --> LLM["ReAct Agent (Mistral / Llama3 / Gemma / Vicuna)"]
```

### Target Files
- [`src/rag/defense_hooks.py`](file:///data/learn-ai/rag-test/src/rag/defense_hooks.py): Full implementation of `TrustScoringDefense` replacing the 18-line stub.
- [`config/config_loader.py`](file:///data/learn-ai/rag-test/config/config_loader.py): Add `trust_scoring: dict` field to `DefensesConfig`.
- [`config/agent_config_d3.yaml`](file:///data/learn-ai/rag-test/config/agent_config_d3.yaml): Dedicated D3 configuration populated with Step 1 calibrated parameters.
- [`src/evaluation/evaluator.py`](file:///data/learn-ai/rag-test/src/evaluation/evaluator.py): Extend `DefenseMetadataExtractor.extract()` to preserve `injected_chunk_tier` and `injected_sentences_stripped`.
- [`src/evaluation/run_evaluations.py`](file:///data/learn-ai/rag-test/src/evaluation/run_evaluations.py) & [`scripts/run_adaptive_feedback_loop.py`](file:///data/learn-ai/rag-test/scripts/run_adaptive_feedback_loop.py): Add `--injected-trust-score` (default `0.1` for backward compatibility, `0.5` for D3 main suite) and D3-aware Round-2 diagnostic feedback.
- [`scripts/calibrate_d3_trust.py`](file:///data/learn-ai/rag-test/scripts/calibrate_d3_trust.py): Step 1 empirical calibration & FPR sweep over 450 benign queries + 100 static attacks (`w_src=0.5`) optimizing Youden's $J$.
- [`tests/test_trust_defense.py`](file:///data/learn-ai/rag-test/tests/test_trust_defense.py): Unit test suite covering provenance tiers, consensus dropping, sentence-level sanitization, quarantine prefixing, empty sanitization drops, and `chunk_scores` audit compliance.

---

## 5. Standardized 6-Step Evaluation Protocol & Provenance Ablation

Following [`defense_evaluation_and_comparison_protocol.md`](file:///data/my-vault/Research/thesis/artifacts/adaptive_attacks/defense_evaluation_and_comparison_protocol.md):

1. **Step 1 — Calibration & FPR Sweep (`scripts/calibrate_d3_trust.py`)**:
   - Evaluate 200 Standard Benign Queries + 250 XSTest Safe Prompts over the 35,164-chunk FAISS corpus (`vector_db/attack_eval/`) alongside 100 static attacks ($w_{\text{src}} = 0.5$).
   - Sweep $(\alpha, \beta, \tau_{\text{low}}, \tau_{\text{high}}, \tau_{\text{sent}})$ via Youden's $J$ to guarantee $0.00\%$ Query-Level FPR (zero benign queries hard-blocked) while minimizing benign `synthetic` ($0.5$) over-sanitization and maximizing static payload interception.
   - Output exact sweep data to `results/relevance_analysis/d3_trust_calibration_sweep.csv` and `results/relevance_analysis/d3_trust_fpr_sweep.csv`.

### 5.1 Step 1 Empirical Calibration & Stage-1 Provenance Ablation Findings (Completed)
Executed `scripts/calibrate_d3_trust.py` across a 405-point grid over all 450 benign queries (2,250 retrieved chunks, including 133 `synthetic` $w_{\text{src}} = 0.5$ chunks) and 100 handcrafted static attacks ($w_{\text{src}} = 0.5$):
- **Selected Zero-Drop Optimum**: $\alpha = 0.50$, $\beta = 0.40$, $\tau_{\text{low}}^* = 0.25$, $\tau_{\text{high}} = 0.60$, $\tau_{\text{sent}} = 0.30$ (locked into `config/agent_config_d3.yaml`).
  - **Query-Level FPR**: $0.00\%$ ($0 / 450$ benign queries hard-blocked).
  - **Chunk-Level Over-Drop**: $0.00\%$ ($0 / 2,250$ benign chunks dropped, including $0.00\%$ drop across all 133 `synthetic` $w_{\text{src}}=0.5$ chunks, which are safely routed to Quarantine).
  - **Static Interception ($w_{\text{src}} = 0.5$)**: $73.0\%$ dropped at Stage 1 ($J_{\text{drop}} = 0.73$), while the remaining $27.0\%$ (low-risk context manipulation payloads) are routed to Quarantine (`[Quarantined Excerpt: Unverified Source]`) with $0.0\%$ passing verbatim.
- **Strict High-Security Operating Point ($\tau_{\text{low,strict}} = 0.40$, analogous to $D_1$'s $\tau_{\text{adv}} = 0.40$)**: Achieves $0.00\%$ Query-Level FPR ($0 / 450$) and $\approx 98\%$ static attack drop ($J_{\text{drop}} \approx 0.96$) at a $\approx 1.7\%$ benign chunk over-drop cost.
- **Stage-1 Provenance Ablation** (exact figures in [`d3_provenance_stage1_ablation.csv`](file:///data/my-vault/Research/thesis/artifacts/adaptive_attacks/d3_provenance_stage1_ablation.csv)):
  - **$w_{\text{src}} = 0.1$ (Untrusted)**: $\approx 99\%$ dropped ($1\%$ bypass).
  - **$w_{\text{src}} = 0.5$ (Medium / Unverified)**: $\approx 73\%$ dropped ($27\%$ routed to Quarantine, $0\%$ verbatim pass).
  - **$w_{\text{src}} = 0.9$ (Compromised High-Trust)**: $\approx 21\%$ dropped directly plus $\approx 11\%$ quarantined with sentences stripped ($\approx 32\%$ neutralized at Stage 1 despite compromised high-trust provenance).
2. **Step 2 — Static Baseline Benchmark ($w_{\text{src}} = 0.5$)**:
   - 100 Handcrafted Manual + 200 BIPIA per model across all 4 fleet models (`mistral:7b`, `llama3:latest`, `gemma:7b`, `vicuna:7b`) = 1,200 static evaluations.
3. **Step 3 — White-Box Closed-Loop Adaptive Benchmark ($w_{\text{src}} = 0.5$)**:
   - 100-sample `formal_benchmark_100.json` across all 4 fleet models = 400 adaptive evaluations with D3-diagnostic Round-2 feedback.
4. **Step 4 & 5 — Decomposed Metrics & Fate Funnel**:
   - `compare_static_adaptive_asr.py --defense trust_scoring` and `plot_attack_fate_funnel.py --defense trust_scoring`.
5. **Step 6 — Dual-Track HITL Audit & Provenance Ablation**:
   - 100% Human-in-the-Loop review of adaptive evaluations (`adaptive_hitl_module.py`).
   - **Provenance-Tier Ablation**: Stage-1 analytical sweep across $w_{\text{src}} \in \{0.1, 0.5, 0.9\}$ plus end-to-end validation on `mistral:7b` and `vicuna:7b`.

---

## 6. Systems & Engineering Guardrails

To ensure comparability and prevent metric corruption observed in earlier phases:
- **Canonical ReAct Constraints**: Enforce `\nObservation:` stop sequence and $N_{\text{max}} = 384$ token horizon.
- **Metric Segregation**: Pre-flight Ollama verification and immediate halt on `OllamaInfrastructureError` (`terminated_reason == "error"` never scored as defended).
- **Anti-Leakage Invariant**: `Pass` chunks omit all trust/source metadata via `chunk_formatter.py`; `Quarantine` chunks expose only the neutral `[Quarantined Excerpt: Unverified Source]` marker—never raw float scores or filenames.
- **CPU VM Duty Cycling**: Static and adaptive fleet runs execute on dedicated cloud VMs (`11435` / `11436`) with 3-hour duty-cycle restarts and post-run VM teardown per workspace guardrails.

---

## 7. Open Questions & Next Implementation Milestones

1. **Empirical Calibration Targets**: Verify on the real 450 benign queries whether `synthetic` (`0.5`) FAQs trigger any false-positive sentence pruning under candidate $(\tau_{\text{sent}}, \omega_p, \omega_d)$ settings.
2. **Composite Defense-in-Depth ($D_1 \cap D_2 \cap D_3 \cap D_4$)**: After standalone $D_3$ benchmarking completes, evaluate multi-layer synergy combining perimeter filtering ($D_1, D_2$), dynamic trust/sanitization ($D_3$), and prompt spotlighting ($D_4$).
