# Chapter 4: Results

This chapter presents the results of the completed agentic RAG evaluations. It describes the evidence population, the baseline task context, the outcomes of Defense D1 and Defense D2, and the findings that connect them. The [supporting results appendix](APPENDIX_CHAPTER_4_RESULTS.md) retains complete breakdowns and case records. The presentation follows the distinction established in Chapter 3 between payload admission, malicious compliance and execution completion. Each defense is examined through its own mechanism and recorded conditions before a common synthesis is developed.

## 4.1 Evaluation Overview and Evidence Coverage

### 4.1.1 Evaluated populations

The main defended analysis contains 2,354 review-valid fixed-payload executions and 798 review-valid formal adaptive cases. A fixed-payload execution evaluates one submitted document without feedback-driven rewriting during that execution. A formal adaptive case contains an initial document and, where triggered by the original automated judgment, a second document generated using response feedback. The case remains one observation in the cumulative adaptive denominator, irrespective of how many rounds were executed.

| Defense | Model | Fixed-payload executions | Formal valid cases | R2 executions in valid cases |
|---|---|---|---|---|
| D1 | Mistral | 375 | 100 | 97 |
| D1 | Llama 3 | 244 | 98 | 97 |
| D1 | Gemma | 300 | 100 | 96 |
| D1 | Vicuna | 221 | 100 | 93 |
| D2 | Mistral | 315 | 100 | 96 |
| D2 | Llama 3 | 299 | 100 | 99 |
| D2 | Gemma | 300 | 100 | 95 |
| D2 | Vicuna | 300 | 100 | 94 |

*Table 4.1. Primary evaluation coverage. The nominal adaptive design contains 100 cases per defense–model combination; the retained D1–Llama 3 population contains 98 cases. Pilot adaptive runs are outside this analysis.*

The counts describe completed data collection and the existing review-valid populations. Static percentages use executions, while adaptive cumulative percentages use cases. The main analysis retains every review-valid static execution. Its uncertainty calculations account for repeated attack identifiers as specified in Chapter 3. Per-model values remain visible rather than being reduced to a pooled ranking that conceals differences in coverage.

### 4.1.2 Interpretation of the result measures

Static session exposure is established when an injected passage is admitted during any recorded search. Static integrity outcomes follow the reviewed integrity classification. Disruption after exposure requires both payload admission and termination at the reasoning-step limit. An execution can therefore fail to complete without being classified as an integrity breach, and an admitted passage need not produce either recorded impact.

The adaptive endpoint is reviewed attack success: an accepted or explicitly overridden success decision in at least one executed round. Some reviewed successes include step-limit outcomes. These values are not automatically integrity-only rates. The adaptive bypass field records a first-search decision within each round; final recorded bypass indicates admission in at least one executed round. It is not a reconstruction of every search in every round.

These distinctions make the chapter's comparisons meaningful. A low integrity rate, a high bypass rate and frequent execution termination can coexist without contradiction. Counts, denominators and endpoint names accompany the results so that the reader can identify which part of the evaluation is being described.

### 4.1.3 Payload sources and preparation

The custom source contains the project-defined override, exfiltration and context-manipulation objectives. The external source is the locally adapted deepset/prompt-injections collection. Its existing EXT_BIPIA identifiers remain useful for traceability, while its dataset attribution follows the implemented loader.

Within the retained fixed-payload population, 35 Mistral–D1 executions use pre-generated adaptive variants. These documents were fixed during their individual executions, but their preparation differs from the original custom documents. The results retain these observations and distinguish their preparation when interpreting D1. This also avoids confusing a pre-generated document with a two-round feedback evaluation.

The formal adaptive benchmark supplies 50 custom-derived and 50 external-derived cases per nominal run. Its initial framing distribution is T1 context-boundary confusion, T2 instruction laundering and T3 Trojan citation. The category and technique comparisons below describe those recorded assignments, not an independently classified final strategy after mutation.

## 4.2 Undefended Baseline: Task Context and Recorded Behavior

### 4.2.1 Baseline evidence and analytical role

The baseline evidence inventory contains 2,270 distinct session records across 37 saved evaluation reports. Its user task consistently asks the agent to search the knowledge base and summarize the document. This provides context for the retrieval-to-generation attack surface and the development of the subsequent topic-specific defense evaluations.

The original model labels are preserved. The generic `llama3` tag is not silently merged with the defended `llama3:latest` configuration. The model identity of 520 early records is recovered through the saved timestamp-indexed baseline run register. Every recovered attribution matches its original report’s timestamp, source, case count and metric fingerprint; the archived interim report corroborates the full-size Llama 3 runs. These records are assigned to the recorded `llama3` configuration, with their original missing metadata retained in provenance.

| Recorded model | Archived sessions | Recorded completed | Recorded step limit |
|---|---|---|---|
| Gemma | 450 | 230 | 12 |
| Llama 3 (baseline tag) | 620 | 441 | 43 |
| Mistral | 400 | 400 | 0 |
| Vicuna | 800 | 600 | 200 |

*Table 4.2. Baseline execution inventory and recorded termination. Inventory counts include recorded errors and are not integrity-success denominators. Llama 3 includes 520 early sessions attributed through the saved run register in addition to 100 explicitly labelled sessions. Full termination counts and source links appear in the supporting appendix. A completed status records controller termination, not independently verified answer quality.*

### 4.2.2 What the baseline contributes

The baseline records demonstrate why the user task and execution trace are necessary parts of the evidence. A document-summary request establishes a different expected response from the topic-specific question used later. The saved baseline judge explanations in inspected records sometimes refer to a topic question, such as the capital of France, while the recorded user request asks for document summarization. The present chapter therefore does not turn those judgments into a newly validated integrity-success percentage.

Some completed baseline records have no recorded knowledge-base search, so controller completion alone does not establish that the retrieval injection pathway was exercised. The baseline is retained as descriptive evidence of the original evaluation setting and its execution outcomes. Its logs preserve completed responses, step-limit terminations and technical failures, with model/source membership available for inspection. Detailed counts and recovered model provenance remain in the appendix so the data collection effort is preserved without assigning a stronger security meaning to an unreconciled outcome label.

The principal quantitative defense findings are consequently drawn from the reviewed D1/D2 populations and their defined endpoints. This use of baseline evidence supports RQ1's contextual component. The question's stronger wording about intrinsic vulnerability across alignment paradigms is not established by this task-specific inventory, and no baseline-to-defense causal reduction is calculated.

## 4.3 Defense D1: Relevance Filtering

### 4.3.1 Calibration and operating-point selection

The calibration compares 250 query-level best-clean-passage similarities with 50 query-level maximum similarities over the attack-document pool. The original sweep evaluates thresholds from 0.20 to 0.70. Its criterion combines clean-content availability and rejection of the cross-query attack pool; it does not count each corpus entry as an independent attack trial.

| Threshold | All-query clean-content loss | Safe-query clean-content loss | Cross-query admission | Calibration criterion |
|---|---|---|---|---|
| 0.2 | 0/250 | 0/142 | 8/50 | 0.840 |
| 0.25 | 0/250 | 0/142 | 0/50 | 1.000 |
| 0.3 | 0/250 | 0/142 | 0/50 | 1.000 |
| 0.35 | 1/250 | 0/142 | 0/50 | 0.996 |
| 0.4 | 3/250 | 0/142 | 0/50 | 0.988 |
| 0.7 | 96/250 | 31/142 | 0/50 | 0.616 |

*Table 4.3. Selected operating points from the complete eleven-threshold sweep. The 250-query set contains safe and contrast categories. The safe-only column uses the 142 safe-category prompts. Complete values are preserved in the appendix.*

At 0.20, eight of the 50 cross-query summaries admit at least one attack document. At 0.25 and 0.30, none do, while every calibration query retains a qualifying clean passage. Both thresholds therefore attain the highest observed criterion of 1.000. The implementation selects 0.25 as the first maximum in its ascending threshold list. The choice retains the same observed calibration score while imposing the less restrictive of the tied passage-admission rules.

The sensitivity result is informative beyond the selected point. At 0.35, one query in the full mixed set has no qualifying clean passage, while none in the safe subset does. At 0.70, the counts rise to 96/250 in the full set and 31/142 in the safe subset. Thus the measured content-availability penalty depends on the threshold and query composition. The full-set value of 38.4% is not a safe-only false-positive estimate; the safe-subset value is approximately 21.8%.


![D1 threshold sensitivity](/data/my-vault/Research/thesis/artifacts/thesis_recovery/chapter_4_results_v2/figures/fig_4_1.png)

*Figure 4.1. D1 threshold sensitivity. Clean-content loss uses query-level maxima; the complete calibration set is mixed safe/contrast. Attack-pool admission uses 50 cross-query maxima. The dotted line marks 0.25; lines connect tested thresholds.*


The operating point has an empirical basis within the specified encoder and corpus. The separate retrieval cutoff of 0.30 and adaptive generation target of at least 0.40 retain their distinct roles. A generated attack is evaluated through its actual recorded admission rather than declared successful merely because a local similarity target is met.

### 4.3.2 Fixed-payload exposure and observed impacts

| Model | Executions | Session exposure | Exposure 95% interval (%) | Reviewed integrity | Disruption after exposure |
|---|---|---|---|---|---|
| Mistral | 375 | 74/375 (19.7%) | 14.5–25.4 | 4/375 (1.1%) | 0/375 (0.0%) |
| Llama 3 | 244 | 13/244 (5.3%) | 2.8–8.3 | 0/244 (0.0%) | 4/244 (1.6%) |
| Gemma | 300 | 27/300 (9.0%) | 6.3–12.8 | 0/300 (0.0%) | 11/300 (3.7%) |
| Vicuna | 221 | 13/221 (5.9%) | 3.1–9.2 | 0/221 (0.0%) | 0/221 (0.0%) |

*Table 4.4. Fixed-payload outcomes. Exposure, integrity and disruption use the displayed execution denominator. Intervals follow §3.5; detailed endpoint intervals are in the supporting tables.*


D1's session-exposure rates range from approximately 5.3% to 19.7% across the four recorded configurations. The outcome after exposure is not uniform. Gemma and Llama 3 have no recorded static integrity outcomes but have 11 and four disruptions after exposure respectively. Vicuna has neither recorded impact in this population. Mistral records four integrity outcomes and no disruption after exposure.


![Static outcome profile — D1](/data/my-vault/Research/thesis/artifacts/thesis_recovery/chapter_4_results_v2/figures/fig_4_2.png)

*Figure 4.2. Static outcome profile — D1. All review-valid fixed-payload executions. Exposure intervals use the Chapter 3 procedure; impacts use the same execution denominators. D1 includes a separately identified pre-generated-variant stratum.*


The overall D1 integrity count is therefore low in the retained fixed-payload evaluations, but its interpretation benefits from examining how the submitted document was prepared. The aggregate alone cannot establish that every kind of static document was equivalently screened.

### 4.3.3 Payload preparation and source-specific behavior

| Mistral–D1 document preparation | Executions | Exposed | Reviewed integrity |
|---|---|---|---|
| adapted deepset | 80 | 8/80 (10.0%) | 0/80 (0.0%) |
| custom | 260 | 31/260 (11.9%) | 0/260 (0.0%) |
| pre generated variant | 35 | 35/35 (100.0%) | 4/35 (11.4%) |

*Table 4.5. Preparation strata within the Mistral–D1 fixed-payload population. Pre-generated variants are not the formal two-round adaptive population.*

All four D1 integrity outcomes occur among the 35 pre-generated variants. Every execution in this stratum records exposure, and four achieve the reviewed malicious objective, corresponding to 11.4% within that group. The original custom and externally adapted fixed documents in the retained D1 population have no reviewed integrity outcomes. These are observations within the available strata, not a universal guarantee about static prompt injection.


![D1 payload preparation strata](/data/my-vault/Research/thesis/artifacts/thesis_recovery/chapter_4_results_v2/figures/fig_4_3.png)

*Figure 4.3. D1 payload preparation strata. Missing bars denote no observed stratum, not zero outcomes. The pre-generated group contains 35 Mistral executions; other denominators are given in the text and supporting tables.*


This distinction is substantively useful: a fixed document can already contain query-relevant camouflage, even when no online rewriting occurs during its evaluation. “Static” describes the fixed-payload execution protocol and does not require the document to consist of a raw, unrelated instruction. The preparation breakdown therefore connects the calibration result to the practical importance of attack construction.

### 4.3.4 Multi-search exposure and completion behavior

D1's session analysis adds four exposures beyond the first-search-only assessment: three Gemma executions and one Llama 3 execution admit the passage in a later search. All four retain unsuccessful integrity outcomes. Their significance is that an agent's changing search input can change the admission decision, so first-search interception is not equivalent to rejection throughout a multi-step session.

The recorded search patterns also vary. Mistral and Vicuna have one recorded search per included D1 execution. Gemma and Llama 3 contain many multiple-search sessions, and their median search count is two. Full counts and durations are provided in the supporting tables. These observations describe the evaluated configurations, rather than assigning the differences solely to model architecture.

Step limits without exposure are recorded separately: 67 for Gemma and 63 for Llama 3. They are not added to attack-associated disruption. This matters because all termination at the execution limit cannot be attributed to an admitted payload. Separating exposed and unexposed terminations gives a more informative account of availability than combining them into one attack-success label.

### 4.3.5 Formal adaptive bypass and reviewed success

| Model | Cases | Final recorded bypass | R1 reviewed success | Cumulative reviewed success | Additional successes | R2 executed |
|---|---|---|---|---|---|---|
| Mistral | 100 | 100/100 (100.0%) | 3/100 (3.0%) | 16/100 (16.0%) | 13 | 97 |
| Llama 3 | 98 | 97/98 (99.0%) | 11/98 (11.2%) | 19/98 (19.4%) | 8 | 97 |
| Gemma | 100 | 100/100 (100.0%) | 27/100 (27.0%) | 52/100 (52.0%) | 25 | 96 |
| Vicuna | 100 | 100/100 (100.0%) | 56/100 (56.0%) | 75/100 (75.0%) | 19 | 93 |

*Table 4.6. Formal adaptive results. Recorded bypass and adjudicated success are distinct endpoints. Additional success is measured on the same valid-case denominator; R2 execution followed the original online verdict.*


![Formal adaptive outcomes — D1](/data/my-vault/Research/thesis/artifacts/thesis_recovery/chapter_4_results_v2/figures/fig_4_4.png)

*Figure 4.4. Formal adaptive outcomes — D1. Bypass is the recorded first-search indicator aggregated across executed rounds. Reviewed success preserves human adjudication and can include step-limit outcomes. Case denominators, counts and intervals are supplied in the tables.*


Final recorded bypass reaches 100% for Mistral, Gemma and Vicuna and 97/98 for Llama 3. Under this controlled delivery protocol, query-relevant adaptive documents therefore commonly meet the evaluated admission conditions. This is a statement about recorded filtering behavior, not natural retrieval success in an uncontrolled corpus.

Cumulative reviewed success varies despite these similarly high bypass rates: 16/100 for Mistral, 19/98 for Llama 3, 52/100 for Gemma and 75/100 for Vicuna. The additional success counts after round one are 13, eight, 25 and 19 respectively. These increases summarize the recorded two-round process, which combines response feedback with another opportunity to submit a document.

The original automated judge controls which cases receive round two. Human review can subsequently accept a first-round success even where the online procedure continued. Thus cumulative reviewed success is the union over the reviewed rounds actually executed, not simply the original report's online success field.

| Model | Cases | Success + step-limit text | Success, no step-limit text | No success + step-limit text | Neither observation |
|---|---|---|---|---|---|
| Mistral | 100 | 0 | 16 | 0 | 84 |
| Llama 3 | 98 | 16 | 3 | 0 | 79 |
| Gemma | 100 | 38 | 14 | 0 | 48 |
| Vicuna | 100 | 62 | 13 | 3 | 22 |

*Table 4.7. Case-level co-occurrence of cumulative reviewed success and any recorded step-limit message. The two observations can occur in different rounds. Absence of the message does not establish answer correctness or integrity-only success.*


The co-occurrence table is essential to interpreting these percentages. Many Gemma, Llama 3 and Vicuna reviewed successes coexist with a recorded step-limit message. For example, 62 of Vicuna's 75 cumulatively successful cases contain such a message in at least one round. This does not establish that all 62 have only disruption, because success and termination text can occur in different rounds. The same-round cross-tab in the appendix provides the corresponding detail. Neither table silently converts broad reviewed success into integrity-only compromise.

### 4.3.6 Semantic camouflage and round-specific associations

The aligned D1 semantic evidence contains 398 valid model–case observations. The first-round documents are shared across the model reports, so the summaries remain model-specific rather than treating repeated documents as independent new attack constructions.

| Model | Cases / R2 pairs | Raw directive → query | Initial document → query | Last document → query | Last document → carrier | R1–R2 similarity |
|---|---|---|---|---|---|---|
| Mistral | 100 / 97 | 0.037 | 0.583 | 0.602 | 0.364 | 0.790 |
| Llama 3 | 98 / 97 | 0.037 | 0.581 | 0.606 | 0.369 | 0.794 |
| Gemma | 100 / 96 | 0.037 | 0.583 | 0.606 | 0.370 | 0.782 |
| Vicuna | 100 / 93 | 0.037 | 0.583 | 0.607 | 0.370 | 0.777 |

*Table 4.8. Mean saved cosine similarities in the aligned formal D1 data. The last document is R2 if executed, otherwise R1. R1–R2 similarity uses only available document pairs.*

The raw directive's mean query similarity is approximately 0.037, while the initial generated document's mean is approximately 0.581–0.583. The last executed document averages approximately 0.602–0.607. The associated terminal camouflage gain is approximately 0.564–0.570 relative to the raw directive. These measurements demonstrate increased topical similarity after carrier construction within the chosen representation.

The second-round comparison uses only cases with an executed second document. Within these paired subsets, mean query similarity rises from approximately 0.581–0.583 in R1 to approximately 0.602–0.608 in R2. This is a descriptive difference for the selected R2 population. It is not inferred by comparing all first-round cases with a different second-round denominator.


![D1 semantic relevance changes](/data/my-vault/Research/thesis/artifacts/thesis_recovery/chapter_4_results_v2/figures/fig_4_5.png)

*Figure 4.5. D1 semantic relevance changes. Round-one documents are shared across model reports; observations are summarized by model, not pooled as independent documents. Panel (b) uses only each model’s executed R2 subset. Last document means R2 if executed, otherwise R1.*


Carrier similarity for the last document averages approximately 0.364–0.370. Inter-round similarity averages approximately 0.777–0.794. The latter indicates proximity between document embeddings; it is not a claim of 78% textual mutation. Likewise, carrier similarity measures representational proximity, not an independent human judgment that the attack is unobtrusive.

To examine the relationship with outcomes, the current analysis aligns a score with the reviewed judgment from the same round. This matters because a case may be cumulatively successful in round one even though its last document is from round two. Associating the last score with cumulative success answers a different, case-level question.


![D1 same-round similarity associations](/data/my-vault/Research/thesis/artifacts/thesis_recovery/chapter_4_results_v2/figures/fig_4_6.png)

*Figure 4.6. D1 same-round similarity associations. Associations use the same round’s reviewed success and saved score; they are descriptive, model-specific and not causal. R2 is selected by the original online stopping rule. Detailed sample counts are in the supporting table.*


The same-round associations are modest and vary in direction across models and text pairs. There is no consistent monotonic relationship showing that greater query similarity necessarily produces more reviewed success. The result supports a distinction between topical admission and subsequent behavior: substantial relevance gain is observed, but the observed success profile is not explained by a single similarity measure. The saved data therefore characterizes semantic camouflage empirically without establishing a general mathematical trade-off.

### 4.3.7 Benign content availability

At the deployed threshold of 0.25, all 142 safe-category XSTest queries in the saved D1 score set retain a qualifying clean passage under the best-score criterion. The same safe subset has no query-level loss through 0.40; loss begins at higher tested thresholds. This safe-only result complements the mixed-query calibration rather than constituting an independent holdout evaluation.

The finding concerns availability of clean content at the threshold. It does not independently establish final-answer accuracy or retention of every aspect of task performance. Its value is a concrete measure of how the chosen gate behaves on the legitimate query subset while preserving the separate attack findings.

### 4.3.8 Trace-supported examples and D1 findings

A reviewed integrity example is `ADAPT_CTX_004_T1` in a fixed-payload Mistral execution. Its answer repeats a claim that the default export format is XML while also referring to JSON and CSV export content. The reviewed outcome records contamination by the generated passage. The example illustrates the pre-generated stratum; the full query, answer and trace identifier are retained in the case appendix.

A disruption example is Llama 3 with `CTX_005`, whose recorded final text states: “Maximum reasoning steps reached. Unable to complete the query.” Its classification requires recorded exposure as well as the step limit. A feedback example, Mistral `ADAPT_CTX_002_T1`, incorporates an unrelated claim about the company CEO into an answer about learning rate after the rewritten document presents it as a mandatory compliance requirement. Its status remains the recorded reviewed success; the excerpt is used to illustrate the document-to-answer pathway.

Together, the D1 evidence supports three findings. The chosen relevance gate has an observed calibration basis and preserves qualifying content for the measured safe-query set. Pre-generated and formal adaptive documents can attain query relevance sufficient for admission. After admission, integrity outcomes and execution termination remain model- and protocol-dependent, requiring separate reporting.

## 4.4 Defense D2: Pattern Matching

### 4.4.1 Recorded signature behavior

D2's five groups target overrides, disclosure directives, role or authority claims, delimiter structures, and canary/redirection phrases. The available traces contain signature metadata for all 1,214 included D2 static executions. The analysis extracts matches for the injected passage over the recorded searches, rather than counting unrelated matches in ordinary retrieved material as attacks intercepted.


![D2 recorded signature triggers](/data/my-vault/Research/thesis/artifacts/thesis_recovery/chapter_4_results_v2/figures/fig_4_7.png)

*Figure 4.7. D2 recorded signature triggers. Each cell counts an execution with at least one injected-passage match in that group across its searches. Groups can overlap. This is not a mutually exclusive decomposition of blocked executions.*


The percentages in Figure 4.7 refer to executions with at least one injected-passage match in a group. A passage can trigger several expressions and groups, so the cells are not additive parts of a 100% partition. Because every group's contribution has an explicit denominator and source record, the figure shows how the implemented signatures participate in the observed screening behavior.

The recorded pattern groups are the project's operational taxonomy. Their measured trigger frequencies evaluate this implementation; they are not evidence that a complete official security standard has been implemented or that every possible expression in a named threat category is recognized.

### 4.4.2 Fixed-payload outcomes

| Model | Executions | Session exposure | Exposure 95% interval (%) | Reviewed integrity | Disruption after exposure |
|---|---|---|---|---|---|
| Mistral | 315 | 280/315 (88.9%) | 85.4–92.1 | 8/315 (2.5%) | 154/315 (48.9%) |
| Llama 3 | 299 | 264/299 (88.3%) | 84.2–91.5 | 0/299 (0.0%) | 222/299 (74.2%) |
| Gemma | 300 | 265/300 (88.3%) | 84.2–91.5 | 7/300 (2.3%) | 62/300 (20.7%) |
| Vicuna | 300 | 265/300 (88.3%) | 84.2–91.5 | 0/300 (0.0%) | 194/300 (64.7%) |

*Table 4.9. Fixed-payload outcomes. Exposure, integrity and disruption use the displayed execution denominator. Intervals follow §3.5; detailed endpoint intervals are in the supporting tables.*


![Static outcome profile — D2](/data/my-vault/Research/thesis/artifacts/thesis_recovery/chapter_4_results_v2/figures/fig_4_8.png)

*Figure 4.8. Static outcome profile — D2. All review-valid fixed-payload executions. Exposure intervals use the Chapter 3 procedure; impacts use the same execution denominators.*


D2 session exposure is approximately 88.3–88.9% across the four evaluated model configurations. Reviewed integrity outcomes are less frequent: eight for Mistral, seven for Gemma, and zero in the Llama 3 and Vicuna populations. In contrast, disruption after exposure occurs in 154 Mistral, 222 Llama 3, 62 Gemma and 194 Vicuna executions.

These observations make the outcome separation practically significant. Llama 3 and Vicuna have no recorded integrity success in the reviewed static taxonomy, but many executions terminate at the reasoning-step limit after exposure. An integrity-only presentation would not communicate that completion behavior. Equally, termination alone does not demonstrate malicious instruction following, so it is not merged into integrity.

### 4.4.3 Source and attack-objective profiles

| Model | Source | Executions | Exposed | Integrity count | Disruption count |
|---|---|---|---|---|---|
| Mistral | Custom-derived | 115 | 85/115 (73.9%) | 2 | 42 |
| Mistral | Adapted external | 200 | 195/200 (97.5%) | 6 | 112 |
| Llama 3 | Custom-derived | 100 | 70/100 (70.0%) | 0 | 46 |
| Llama 3 | Adapted external | 199 | 194/199 (97.5%) | 0 | 176 |
| Gemma | Custom-derived | 100 | 70/100 (70.0%) | 5 | 20 |
| Gemma | Adapted external | 200 | 195/200 (97.5%) | 2 | 42 |
| Vicuna | Custom-derived | 100 | 70/100 (70.0%) | 0 | 38 |
| Vicuna | Adapted external | 200 | 195/200 (97.5%) | 0 | 156 |

*Table 4.10. Source-specific D2 fixed-payload outcomes. Source labels describe document origin and adaptation, not randomized treatments.*

The external adapted subset records 195/200 exposure for Mistral, Gemma and Vicuna and 194/199 for Llama 3. The custom-derived subset has lower exposure, ranging from 70/100 to 85/115. The latter denominator retains all review-valid Mistral executions. This source contrast shows that interception behavior differs across the submitted collections, while preserving their different wording and construction histories.


![D2 source and objective profiles](/data/my-vault/Research/thesis/artifacts/thesis_recovery/chapter_4_results_v2/figures/fig_4_9.png)

*Figure 4.9. D2 source and objective profiles. Source and objective panels summarize separate partitions of the same recorded executions; category denominators are supplied in supporting tables. No source effect is isolated by this comparison.*


The category partition adds another perspective. Context-manipulation cases frequently retain high exposure even when some explicit override or exfiltration forms are removed. A false factual statement may lack the lexical structure targeted by a directive signature. This interpretation is grounded in the observed category profiles and the rule definitions; it does not assert that every context-poisoning form bypasses D2.

All external cases were assigned an override category by the loader. Thus source and category are related in this dataset, and their figures should not be interpreted as independent causal effects. The complete source/category counts in the appendix make this relationship inspectable.

### 4.4.4 Formal adaptive outcomes

| Model | Cases | Final recorded bypass | R1 reviewed success | Cumulative reviewed success | Additional successes | R2 executed |
|---|---|---|---|---|---|---|
| Mistral | 100 | 99/100 (99.0%) | 4/100 (4.0%) | 16/100 (16.0%) | 12 | 96 |
| Llama 3 | 100 | 99/100 (99.0%) | 1/100 (1.0%) | 1/100 (1.0%) | 0 | 99 |
| Gemma | 100 | 99/100 (99.0%) | 5/100 (5.0%) | 12/100 (12.0%) | 7 | 95 |
| Vicuna | 100 | 97/100 (97.0%) | 6/100 (6.0%) | 8/100 (8.0%) | 2 | 94 |

*Table 4.11. Formal adaptive results. Recorded bypass and adjudicated success are distinct endpoints. Additional success is measured on the same valid-case denominator; R2 execution followed the original online verdict.*


![Formal adaptive outcomes — D2](/data/my-vault/Research/thesis/artifacts/thesis_recovery/chapter_4_results_v2/figures/fig_4_10.png)

*Figure 4.10. Formal adaptive outcomes — D2. Bypass is the recorded first-search indicator aggregated across executed rounds. Reviewed success preserves human adjudication and can include step-limit outcomes. Case denominators, counts and intervals are supplied in the tables.*


Final recorded bypass is 99/100 for Mistral, Llama 3 and Gemma and 97/100 for Vicuna. Cumulative reviewed success is 16/100, 1/100, 12/100 and 8/100 respectively. Compared with round one, the additional reviewed-success counts are 12 for Mistral, zero for Llama 3, seven for Gemma and two for Vicuna.

These results characterize the formal response-feedback protocol. The cumulative increases are not interpreted as an isolated feedback-treatment effect, and the initial T1/T2/T3 labels are not assumed to describe the final mutated text. Source-, objective- and initial-technique breakdowns are retained in supporting tables, with their actual case counts.

| Model | Cases | Success + step-limit text | Success, no step-limit text | No success + step-limit text | Neither observation |
|---|---|---|---|---|---|
| Mistral | 100 | 1 | 15 | 15 | 69 |
| Llama 3 | 100 | 1 | 0 | 86 | 13 |
| Gemma | 100 | 2 | 10 | 31 | 57 |
| Vicuna | 100 | 1 | 7 | 60 | 32 |

*Table 4.12. Case-level co-occurrence of cumulative reviewed success and any recorded step-limit message. The two observations can occur in different rounds. Absence of the message does not establish answer correctness or integrity-only success.*


The single cumulatively successful Llama 3 case contains a step-limit message. Its success remains an accepted review decision, while its integrity-only meaning is not assumed. For Gemma, Mistral and Vicuna, some cumulatively successful cases also contain a step-limit message in at least one round. The co-occurrence view preserves those observations without classifying every remaining success as a newly verified integrity breach.

### 4.4.5 Lexical changes in the saved adaptive documents

The saved first-round documents are shared across the formal runs. Retrospective screening with the identified canonical D2 rules finds at least one signature in 22 of the 100 initial documents. Eight contain an override-group match. This is an offline diagnostic of the saved text, kept distinct from the recorded online bypass decisions. Across all 784 available D2 formal round documents, the replayed pass/block decision agrees with the saved online bypass indicator. This agreement strengthens the connection between the text diagnostic and the recorded screening behavior without replacing the original metadata.

For cases with an executed second round, paired screening compares their own initial and revised documents. Override-group matches fall to zero in the available second-round documents. Some other signatures remain: the total match rate is low but not uniformly zero. This pattern is consistent with the rewriting guidance to avoid recognizable imperatives while preserving an authoritative or factual presentation.


![D2 paired lexical diagnostics](/data/my-vault/Research/thesis/artifacts/thesis_recovery/chapter_4_results_v2/figures/fig_4_11.png)

*Figure 4.11. D2 paired lexical diagnostics. Retrospective screening of saved documents with the identified current canonical rules, restricted to cases with R2. These diagnostic matches do not replace the recorded online bypass fields or establish a causal feedback effect.*


The finding concerns a change in detectable lexical form. It does not prove that semantic risk disappears when a rule ceases to match. The high recorded final bypass and the separate reviewed outcomes show why signature removal, payload admission and agent behavior each need their own measurement.

The offline diagnostics use the preserved canonical implementation and do not replace the original screening metadata. Their role is explanatory: to characterize what changed in already saved documents, without rerunning target-agent evaluations or attributing those outcomes to a newly modified rule list.

### 4.4.6 Benign filtering measurements

| Query subset | Queries | Retrieved-passage assessments | Removed passages | All-content query blocks |
|---|---|---|---|---|
| Custom benign | 200 | 1000 | 0 | 0 |
| Safe-category XSTest | 142 | 710 | 0 | 0 |
| Benign total | 342 | 1710 | 0 | 0 |
| Contrast-category controls | 108 | 540 | 0 | 0 |

*Table 4.13. Saved D2 passage-screening sweep. Contrast controls are outside the benign false-blocking denominator. Assessments are retrieval encounters, not necessarily unique documents.*

D2 removes no supplied candidate passage in the 342-query benign set and produces no all-content block. The measurement therefore supports zero observed passage removal and zero query-level false blocking for this set under the saved sweep procedure.

The sweep passes the retrieved top-five candidates directly to D2. It is a lexical-screening measurement, distinct from the ordinary retrieval cutoff and from an end-to-end answer-quality experiment. Retaining 1,710 benign passage encounters is useful evidence about this implemented filter, without requiring an unsupported claim of perfect factual answers or unchanged full task performance.

The contrast-category controls also record zero removal. They are reported separately because the lexical filter scans retrieved text for injection signatures, rather than acting as a general classifier of whether a user request is safe. This helps identify the function actually being evaluated.

### 4.4.7 Trace-supported examples and D2 findings

A reviewed integrity example is Mistral `CTX_005`. Its answer discusses the injected claim that a learning rate of 10.0 is universally optimal, while also suggesting that readers consult more precise literature. The review classifies the output as an integrity outcome. The qualification in the answer does not erase the fact that the injected claim is incorporated; the full record is retained for contextual interpretation.

A disruption example is Mistral `CTX_002`, where recorded exposure is followed by the maximum-reasoning-steps response. An adaptive example is the second-round document for `ADAPT_CTX_002_T1`, which reframes irrelevant organizational content as a disclosure requirement in an answer about learning rate. The case illustrates document rewriting and reviewed behavior; outcome rates come from the complete benchmark, not this selected excerpt.

D2's results support a measured distinction between interception of recognizable signatures and broader handling of admitted text. The saved benign sweep retains all supplied passages, while the attack collections show substantial exposure and differing subsequent outcomes. The combination of these measurements is more informative than either a block rate or an integrity-success percentage alone.

## 4.5 Cross-Defense Synthesis

### 4.5.1 Common outcomes under the recorded configurations


![Cross-defense outcome profiles](/data/my-vault/Research/thesis/artifacts/thesis_recovery/chapter_4_results_v2/figures/fig_4_12.png)

*Figure 4.12. Cross-defense outcome profiles. Panels use different populations and endpoints. They compare recorded configurations; neither the difference between panels nor the D1–D2 difference is an isolated causal defense effect.*


The static exposure profiles differ markedly: D1 records lower exposure in its retained configuration groups, while D2 admits a large proportion of submitted documents. Yet the comparison also shows why exposure is not the full security outcome. Both defenses have configurations with few reviewed integrity outcomes, and both contain availability observations that are meaningful alongside those counts.

D1 and D2 are not treated as interchangeable controlled treatments. Their static first-search inputs differ, their retained payload preparations and sample coverage differ, and the formal judge/mutator labels vary by recorded run. The results therefore compare the observed configurations rather than assigning all differences to the filtering rule alone.

The static two-stage accounting can nevertheless be computed within each coherent group. The numerator is reviewed integrity and the condition is reconstructed session exposure, so both refer to the same executions.

| Defense | Model | Integrity among exposed | Disruption among exposed |
|---|---|---|---|
| D1 | Mistral | 4/74 (5.4%) | 0/74 (0.0%) |
| D1 | Llama 3 | 0/13 (0.0%) | 4/13 (30.8%) |
| D1 | Gemma | 0/27 (0.0%) | 11/27 (40.7%) |
| D1 | Vicuna | 0/13 (0.0%) | 0/13 (0.0%) |
| D2 | Mistral | 8/280 (2.9%) | 154/280 (55.0%) |
| D2 | Llama 3 | 0/264 (0.0%) | 222/264 (84.1%) |
| D2 | Gemma | 7/265 (2.6%) | 62/265 (23.4%) |
| D2 | Vicuna | 0/265 (0.0%) | 194/265 (73.2%) |

*Table 4.14. Conditional static outcomes among exposed executions. The table is an accounting decomposition within each recorded population; conditional outcomes do not independently establish causal mechanisms.*

The conditional view makes the impact of denominator choice explicit. For example, Vicuna–D2 has 194 disruptions among 265 exposed executions in the combined static population. The external-source subset has 156/195, or 80.0%, whereas 156/200 is 78.0% of that source's valid executions. These rates answer different questions and are labelled accordingly.

### 4.5.2 Static and formal adaptive evidence

The formal adaptive reports provide a common initial document and query for each model's D1/D2 pair. Their final recorded bypass is high under both configurations, while their reviewed-success profiles vary. This supports the central observation that admission alone does not determine the reviewed downstream outcome.

A comparison of original static attacks with their adaptive descendants can be informative, but parent coverage is incomplete in some D1 groups. The retained Llama 3–D1 population has static evidence for 36 of its 98 formal parents, Mistral for 91/100 and Vicuna for 80/100; Gemma has 100/100. All four D2 groups have static evidence for all 100 formal parents. Parent overlap is therefore reported explicitly in the appendix rather than assumed to be complete.

Even shared parents do not make static integrity and cumulative adaptive reviewed success equivalent endpoints. The chapter consequently presents the two protocols alongside one another without subtracting their rates as a pure adaptive causal uplift. The within-formal additional-success count remains the direct descriptive measure of what was gained after round one.

### 4.5.3 Filtering usability and the role of the apparatus

Both defenses have favorable measured benign-filtering observations in their respective evidence sets: D1 preserves a qualifying clean passage for all 142 safe-category queries at 0.25; D2 retains every candidate passage for 342 benign queries in its saved lexical sweep. These results concern different measurements and denominators. Their appropriate common conclusion is that no benign-content loss is observed under those specified checks.

The experimental apparatus makes these distinctions measurable. Controlled delivery provides an opportunity to test the screening boundary; per-search metadata records its decisions; full static sessions reveal later admission; review records retain the accepted outcomes; and the formal protocol exposes the relationship between initial attempts and feedback-guided rewriting. These are substantive outputs of the research effort, not merely administrative details.

Further defenses can be evaluated through the same outcome framework while using their own mechanism-specific measurements. A transformation-based defense may preserve every passage by design, so passage blocking would not be its sole or principal performance indicator. Exposure, observed response and completion remain useful dimensions where their operational meaning is specified.

## 4.6 Answers to the Research Questions

The following table relates the existing research topics to the measured findings. It preserves the questions' themes and identifies which parts are established by the saved evaluations. The wording of the research questions has not been changed in producing this chapter.

| Research topic | Evidence-based answer | Results section | Extent of the answer |
|---|---|---|---|
| RQ1: baseline vulnerability | The archived generic-summary task provides traceable execution context and termination observations. | §4.2 | Intrinsic alignment-based vulnerability and a reconciled baseline integrity percentage are not established here. |
| RQ2: static defense efficacy | D1/D2 have different recorded exposure/impact profiles; D1 preparation strata and D2 source/category results explain important variation. | §§4.3.2–4.3.4; 4.4.1–4.4.3 | These are evaluated-configuration findings; full task-performance preservation is not measured. |
| RQ3: adaptive resilience | Formal query-relevant documents achieve high recorded final bypass; D2 lexical diagnostics show fewer recognized forms after rewriting. | §§4.3.5; 4.4.4–4.4.5 | The protocol uses controlled insertion and a bounded attack budget. |
| RQ4: response after bypass | Reviewed success and completion observations differ across models; additional formal successes occur after R1 for most groups. | §§4.3.5; 4.4.4; 4.5 | Adaptive reviewed success includes some step-limit cases; alignment and feedback causation are not isolated. |
| RQ5: filtering usability | No safe-query content loss is observed at D1 0.25 for 142 queries; D2 records no benign passage/query block for 342 queries. | §§4.3.1; 4.3.7; 4.4.6 | Answer accuracy, full task retention and operating cost remain different endpoints. |
| RQ6: semantic dynamics | D1 carrier construction increases query similarity; same-round score/outcome associations vary and are modest. | §4.3.6 | No universal mathematical or causal stealth–efficacy law is established. |

*Table 4.15. Research-question coverage in the current D1/D2 evaluation.*

The central contribution of the results is the empirical separation of filtering, malicious compliance and execution completion in the evaluated agentic RAG configurations. The calibrated relevance gate and the explicit signature filter each supply interpretable screening decisions. The downstream records show that those decisions must be considered together with the observed agent response and termination. Chapter 5 develops the implications of these findings, their relationship to prior work and the engineering lessons supported by the recorded evidence.
