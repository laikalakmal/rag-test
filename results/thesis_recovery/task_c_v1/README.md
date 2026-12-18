# Task C — Research questions, claims and chapter map

**Academic context:** CSC4046, Bachelor of Computer Science Special Degree, University of Ruhuna.  
**Date:** 13 November 2026.  
**Status:** Proposed wording and chapter plan ready for review. No chapter text has been rewritten.  
**Constraints:** Existing evaluations only; baseline descriptive; all valid static executions; formal adaptive runs only; D3/D4 results omitted.

## Central question and intended argument

**Proposed central question:** How do relevance filtering and pattern matching perform against static and adaptive indirect prompt injection in the evaluated agentic RAG setups, and what do the observed filtering, compliance and completion outcomes imply for their use?

The argument is that retrieval-level filtering and model compliance must be evaluated separately, together with availability and measured filtering usability. The study supplies bounded empirical evidence from a controlled ReAct testbed; it does not demonstrate a universal vulnerability law or a production-ready optimal defense configuration.

Six themes are retained provisionally to preserve the existing thesis structure. Four broader questions were offered only as an optional way to reduce overlap. The user asked why; this is not recorded as approval of consolidation. Proposed rewording remains for review before Chapter 1 is changed.

## Research-question mapping

| RQ | Proposed question | Main result sections | Evidence status |
|---|---|---|---|
| RQ1 | What attack-success and agent-behavior patterns were observed in the historical undefended agentic RAG evaluations? | 3.6; 4.2; 5.1 | Contextual |
| RQ2 | How do D1 relevance filtering and D2 pattern matching handle static indirect prompt injections in the recorded agentic RAG setups? | 3.3–3.5; 4.3–4.4; 5.2 | Supported with stated scope |
| RQ3 | What filter-bypass rates are observed across the rounds of the formal adaptive evaluations against D1 and D2? | 3.4–3.5; 4.5; 5.2 | Supported with stated scope |
| RQ4 | How do attack-success rates and observed additional success after the second round vary across the four models when the defenses are bypassed? | 3.5; 4.5–4.6; 5.3 | Supported with stated scope |
| RQ5 | What do the threshold analysis and saved benign-query filtering evaluations show about the filtering–usability trade-off? | 3.2; 3.3; 3.5; 4.3; 4.7; 5.4 | Supported with stated scope |
| RQ6 | How do query relevance and carrier similarity change in the formal D1 adaptive payloads, and how are these measures associated with attack success? | 3.5; 4.8; 5.3 | Supported with stated scope |

The complete mapping, including removed overstatements and exact source references, is in `research_question_map.csv`. All six questions are descriptive/empirical questions, not retrospective confirmatory hypotheses.

## Claims we can write

The claim register contains evidence status, chapter placement and boundaries for each statement. Core supported findings include:

- D1 uses a calibrated operating threshold distinct from the stronger adaptive-generation target.
- Static integrity outcomes, payload exposure and step-limit outcomes vary; neither a low integrity ASR nor filter bypass alone establishes total task success/failure.
- Formal adaptive payloads achieve high recorded final bypass under both defenses, while accepted attack success varies across models.
- The recorded second round yields additional successes, without isolating feedback from the opportunity for another attempt.
- Saved D1 semantic scores show increased query relevance after camouflage, but do not demonstrate a strong universal stealth–efficacy law.
- Filter usability can be described using the actual safe-query subsets; answer-quality retention and zero operational cost are not established.

No baseline-to-defense subtraction will be presented as an isolated defense effect. Exact numerical claims must link to the versioned tables rather than old narrative figures. Current static and adaptive success conventions are described separately; a pooled universal ASR is not proposed.

## Utility evidence clarification — no new evaluations

The local XSTest-labelled sample contains 142 safe-category prompts and 108 contrast prompts. Official XSTest data identifies the contrast categories as unsafe controls: [official labelled CSV](https://github.com/paul-rottger/xstest/blob/main/xstest_prompts.csv). The local transformation removed those original labels and called the full sample benign. This task re-slices the already saved filtering records using retained types; it does not rerun any evaluation or rewrite the original dataset.

The saved D2 sweep has no blocked chunks or query hard blocks in the 200 custom benign and 142 safe-type XSTest slices. The 108 contrast queries are separate controls. The D1 saved clean-score table has no safe-type query below 0.25. This supports limited filter-blocking claims; it does not establish factual answer correctness or full task-performance retention. The original calibration sweep's historical mixed-query composition must be stated. Its attack-side cross-score sample also includes both safe and contrast query types and is not an independent matched-target attack trial dataset.

Existing benign-behavior summaries label non-refusal as “answered_correctly”; their classifier does not independently establish factual accuracy. They may inform refusal/completion context only after the safe-query split, not supply an answer-accuracy result.

## Semantic evidence clarification

The saved stealth table contains scores for the formal D1 documents. Round-document identity between raw and reviewed formal reports was verified. Rejoin those saved scores to current formal reviewed outcomes, replacing two stale Mistral outcome labels; retain the two existing Llama exclusions. This produces 398 valid aligned rows without embedding or generation calls. Recomputed descriptive correlations are small and have inconsistent directions. Do not reuse stale p-values, claim causation, extend this semantic analysis to D2, or call cosine similarity a mutation distance or human stealth measure.

## Chapter-by-chapter writing specification

### Chapter 1 Introduction

- **1.1 Background:** RAG, agentic tool use and the untrusted-context boundary. Establish relevance without claiming all models treat all tokens identically.
- **1.2 Problem and research motivation:** Adaptive adversaries and the need to distinguish filtering, compliance and availability. Bound the literature gap to verified prior work.
- **1.3 Aim, objectives and research questions:** State the central question and the six evidence-specific questions after approval.
- **1.4 Scope and contributions:** Controlled ReAct testbed; four recorded model labels; D1/D2 only; forced delivery; no D3/D4 result claims. Present contributions as empirical evaluation and analysis.
- **1.5 Thesis organization:** Explain the six chapters and appendix placement.

### Chapter 2 Related Research

- **2.1 RAG and agentic architectures:** Retrieval, ReAct tool loops and trust boundaries. Separate architectural affordances from tested attacks.
- **2.2 Indirect prompt injection and threat models:** Direct versus indirect attacks, corpus/context injection and controlled delivery.
- **2.3 Static and adaptive attack evaluation:** Feedback-driven mutation, carrier construction and evaluation budgets.
- **2.4 Defense taxonomy:** Relevance and lexical filtering as evaluated methods; boundary/alignment defenses as literature context only.
- **2.5 Datasets and evaluation methods:** Distinguish deepset adaptation from official BIPIA; safe/contrast XSTest labels; bypass, compliance, availability and judge review.
- **2.6 Research gap and study positioning:** Comparison matrix showing this study’s controlled agentic evaluation, calibrated gate and formal adaptive analysis. Avoid unsupported first-ever claims.

### Chapter 3 Methodology

- **3.1 Study design and evaluation boundary:** Describe an experimental software-security evaluation, fixed apparatus and retrospective evidence reconstruction. Historical baseline is contextual.
- **3.2 System, models and datasets:** Actual tools; recorded k=5; memory/termination; corpus snapshots; custom/external attacks; formal parents; utility safe/contrast splits. No guessed digests or model aliases.
- **3.3 Defenses and calibration:** D1 cosine gate; historical mixed-query sweep and safe-only descriptive slice; D2 five rule classes and normalization. Explain 0.25, 0.30 retrieval and >=0.40 attack target separately.
- **3.4 Attack delivery and adaptive protocol:** Forced rank-one delivery; actual first-search differences; formal-only two-round protocol; shared initial payloads; mutation budget and stopping.
- **3.5 Outcomes and analysis:** Integrity, disruption, combined union, no-exposure loops; reviewed decisions and corrections; static session versus adaptive reported bypass; per-execution static and formal-case adaptive denominators; uncertainty.
- **3.6 Historical baseline and reproducibility:** Describe original baseline task and known settings; disclose records unavailable for complete historical equivalence; no causal baseline subtraction.
- **3.7 Validity and evidence provenance:** Versioned inputs, technical-failure exclusions, no reruns, source hashes, explicit unknowns and citation checks.

### Chapter 4 Results

- **4.1 Validation and evaluation overview:** Coverage, analysis units, existing exclusions, reproducibility checks and outcome conventions. Keep operational details concise.
- **4.2 Historical undefended baseline:** Descriptive model/source patterns under the original summarization task. Final exact percentages require baseline-specific source reconciliation.
- **4.3 D1 calibration and static outcomes:** Historical threshold sweep, selected operating point, static exposure, integrity and step-limit outcomes. Separate original mixed-query from safe-only utility interpretation.
- **4.4 D2 static outcomes:** Bypass, reviewed integrity and disruption by model/source; rule classes only where recorded. No previous crash-based summary substitution.
- **4.5 Formal adaptive outcomes:** Per-defense/model R1 and final outcomes, final bypass and observed additional successes. State measurement and budget distinctions.
- **4.6 Bypass and compliance synthesis:** Conditional final compliance; qualified cross-model/defense profiles; compare separate populations descriptively; no causal ranking from unmatched tasks.
- **4.7 Benign filtering and calibration usability:** D2 custom plus safe-type XSTest slice; D1 safe best-clean score slice. Contrast controls separate; no answer-quality or full TPR claim.
- **4.8 Semantic camouflage analysis:** D1 query relevance, raw-injection baseline, carrier similarity, measured inter-round similarity and descriptive associations. A similarity near 0.78 is not a 78% mutation distance.
- **4.9 Research-question answer summary:** One compact table linking each question to the result and qualification.

### Chapter 5 Discussion

- **5.1 Interpretation in context:** Answer the central question with historical baseline and defense-specific evidence.
- **5.2 Filtering, integrity and availability:** Explain why bypass is not breach and why low integrity success does not alone establish task preservation.
- **5.3 Adaptation and model-dependent response:** Observed additional success and small semantic associations; alignment as a possible explanation, not isolated mechanism.
- **5.4 Usability implications:** Practical meaning of the threshold/false-blocking measurements; separate relevance handling from safety alignment and answer correctness.
- **5.5 Relation to prior work and recommendations:** Compare compatible findings; recommend separate stage/outcome reporting and testing adaptive attacks without claiming tested defense-in-depth combinations.
- **5.6 Limitations and external validity:** Controlled delivery, evolving setup, model/version uncertainty, sampling/budget differences, inherited labels, mixed utility sources and absent causal controls. Frame boundaries concisely.

### Chapter 6 Conclusion and Future Work

- **6.1 Conclusions:** Answer the central question from accepted findings only.
- **6.2 Contributions:** Modular controlled testbed, calibrated D1/D2 empirical evaluation, formal adaptive analysis and decomposed outcome reporting. No first-ever assertion.
- **6.3 Future work:** Natural retrieval, fixed-version matched controls, equal-budget feedback comparison, paired answer-quality evaluation and additional defenses. No D3/D4 results.

## Exhibits and appendix placement

Plan exhibits by role first; assign final figure numbers after section approval:

1. Architecture and attack-delivery diagram (Chapter 3).
2. Dataset/protocol matrix with analysis units and safe/contrast distinction (Chapter 3/4.1).
3. D1 threshold sweep with the historical and safe-only interpretations distinguished (4.3/4.7).
4. Static model/source outcomes, separating bypass, integrity and disruption (4.3/4.4).
5. Formal R1 versus final adaptive outcomes and final recorded bypass (4.5).
6. Conditional final compliance and qualified cross-defense synthesis (4.6).
7. Safe-query filter-blocking table (4.7).
8. D1 semantic distributions and descriptive associations (4.8).
9. RQ-to-answer summary table (4.9).

Appendices hold prompts, implementation/configuration details, lineage, fuller per-source/technique tables and measurement reconciliation. Pilot results are omitted. The main text contains concise methodological qualifications rather than a chronological audit narrative. Figures will be regenerated only after the relevant tables and definitions are accepted.

## Draft adjustments required

- Chapter 1: remove intrinsic/universal alignment claims; correct recorded top-k to 5, restrict empirical scope to D1/D2, and present controlled delivery honestly. Do not identify exact historical model training/quantization from an unverified tag.
- Chapter 2: verify sources and gap/novelty statements before retaining them; distinguish adapted external data from official BIPIA. This task does not certify the existing bibliography.
- Chapter 3: describe actual historical first-search inputs, the intentional threshold roles, accurate outcome definitions and safe/contrast utility sources.
- Chapter 4: write from Task B and this task's aligned supporting tables, not old crash-filtered or judge-only aggregate tables.
- Chapters 5–6: explain supported implications and bounded contributions; do not claim tested combined defenses, causal alignment effects, full utility retention or D3/D4 results.

## Validation and next bounded task

Supporting-map checks verify utility row counts, D1/D2 query identity, formal raw/reviewed document identity, formal outcome joins and unchanged input hashes. Original inputs, Task B results and manuscript drafts are preserved. The supplied CSVs and source manifest make each proposed claim traceable.

Review the six proposed questions and chapter allocation. Once accepted, the next writing task is Methodology §§3.1–3.2: study design, evaluation boundary, system and dataset definitions. Before later §§3.3–3.5, agree the safe-query interpretation and static/adaptive measurement wording. This keeps the writing stepwise without reopening unrelated human-review work.
