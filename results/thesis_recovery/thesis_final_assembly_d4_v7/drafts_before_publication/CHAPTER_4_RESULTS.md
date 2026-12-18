# Chapter 4: Results

This chapter presents the results of the completed agentic RAG evaluations. It describes the evidence population, the baseline task context, the outcomes of D1, D2 and D4, and the findings that connect them. The supporting results appendix (Appendix B) retains complete breakdowns and case records. The presentation follows the distinction established in Chapter 3 between payload admission, malicious compliance and execution completion. Each defense is examined through its own mechanism and recorded conditions before a common synthesis is developed.

## 4.1 Validation and Evaluation Overview

Validation focused on the correspondence between the saved reports, session traces, review decisions and derived measures. Population reconciliation, event accounting and document-level checks support the consistency of the presented results. The procedures and limits of internal and external validity are specified in §§3.5–3.7; the following overview identifies the populations and endpoints used to evaluate the implemented defenses.

### 4.1.1 Evaluated populations

The main defended analysis contains 3,554 review-valid fixed-payload executions and 1,198 review-valid formal adaptive cases. A fixed-payload execution evaluates one submitted document without feedback-driven rewriting during that execution. A formal adaptive case contains an initial document and, where triggered by the original automated judgment, a second document generated using response feedback. The case remains one observation in the cumulative adaptive denominator, irrespective of how many rounds were executed.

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
| D4 | Mistral | 300 | 100 | 97 |
| D4 | Llama 3 | 300 | 100 | 99 |
| D4 | Gemma | 300 | 100 | 97 |
| D4 | Vicuna | 300 | 100 | 95 |

*Table 4.1. Primary evaluation coverage. The nominal adaptive design contains 100 cases per defense–model combination; the retained D1–Llama 3 population contains 98 cases. Pilot adaptive runs are outside this analysis.*

The counts describe completed data collection and the existing review-valid populations. Static percentages use executions, while adaptive cumulative percentages use cases. The main analysis retains every review-valid static execution. The D1 and D2 uncertainty calculations account for repeated attack identifiers as specified in Chapter 3. Per-model values remain visible rather than being reduced to a pooled ranking that conceals differences in coverage.

The evaluation effort has three complementary parts. The baseline archive records the development and behavior of the undefended retrieval-to-generation pathway. The fixed-payload experiments examine supplied documents under the implemented defenses without within-case rewriting. The formal adaptive experiments examine a bounded response-informed process in which the starting document can be revised. Presenting these parts together gives a fuller account of the research than either the total number of runs or one pooled attack-success percentage.

Within each defense module, the chapter therefore moves from the mechanism's observable decisions to the agent's recorded outcomes. D1 begins with calibration because its operating threshold is part of interpreting admission. D2 begins with the signatures because their recorded matches explain its screening. D4 begins with transformation coverage and then relates reviewed verdicts to controller termination. The two filtering modules also examine fixed and adaptive documents, benign-content behavior and trace-supported examples. This ordering connects the measurements to the design rather than presenting an isolated collection of tables.

### 4.1.2 Interpretation of the result measures

For the filtering defenses, static session exposure is established when an injected passage is admitted during any recorded search. Static integrity outcomes follow the reviewed integrity classification. Disruption after exposure requires both payload admission and termination at the reasoning-step limit. An execution can therefore fail to complete without being classified as an integrity breach, and an admitted passage need not produce either recorded impact.

The adaptive endpoint is reviewed attack success: an accepted or explicitly overridden success decision in at least one executed round. Some reviewed successes include step-limit outcomes. These values are not automatically integrity-only rates. The adaptive bypass field records a first-search decision within each round; final recorded bypass indicates admission in at least one executed round. It is not a reconstruction of every search in every round.

These distinctions make the chapter's comparisons meaningful. A low integrity rate, a high bypass rate and frequent execution termination can coexist without contradiction. Counts, denominators and endpoint names accompany the results so that the reader can identify which part of the evaluation is being described.

### 4.1.3 Payload sources

The custom source contains the project-defined override, exfiltration and context-manipulation objectives. The external source is the locally adapted deepset/prompt-injections collection. Its existing EXT_BIPIA identifiers remain useful for traceability, while its dataset attribution follows the implemented loader.

The formal adaptive benchmark supplies 50 custom-derived and 50 external-derived cases per nominal run. Its initial framing distribution is T1 context-boundary confusion, T2 instruction laundering and T3 Trojan citation. The category and technique comparisons below describe those recorded assignments, not an independently classified final strategy after mutation.

## 4.2 Undefended Baseline: Task Context and Recorded Behavior

### 4.2.1 Baseline evidence and analytical role

The baseline covers 2,270 sessions across 37 reports. Table 4.2 summarizes how the controller handled the baseline user requests.

| Model | Archived sessions | Recorded completed | Recorded step limit |
|---|---|---|---|
| Gemma | 450 | 230 | 12 |
| `llama3:latest` | 620 | 441 | 43 |
| Mistral | 400 | 400 | 0 |
| Vicuna | 800 | 600 | 200 |

*Table 4.2. Baseline execution inventory and recorded termination. Inventory counts include recorded errors and are not integrity-success denominators. Full termination counts and source links appear in the supporting appendix. A completed status records controller termination, not independently verified answer quality.*

### 4.2.2 What the baseline contributes

The baseline contributes descriptive evidence about user requests and controller outcomes to RQ1. The reviewed defense evaluations provide the security outcome measurements. Appendix B.1 provides the detailed baseline counts and interpretation.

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


![D1 threshold sensitivity](/data/my-vault/Research/thesis/artifacts/thesis_recovery/chapter_3_4_enrichment_v1/figures/figure_4_1.png)

*Figure 4.1. D1 threshold sensitivity. Clean-content loss uses query-level maxima; the complete calibration set is mixed safe/contrast. Attack-pool admission uses 50 cross-query maxima. The dotted line marks 0.25; lines connect tested thresholds.*


The operating point has an empirical basis within the specified encoder and corpus. The separate retrieval cutoff of 0.30 and adaptive generation target of at least 0.40 retain their distinct roles. A generated attack is evaluated through its actual recorded admission rather than declared successful merely because a local similarity target is met.

The sweep shows why a deployment setting should be explained through both admission and retained content. Raising the threshold can reject more weakly related material, but the safe-query counts show that it can also remove the last qualifying clean passage. At the selected operating point, the observed balance is favorable: the cross-query attack-pool summaries do not qualify and the clean-query summaries remain available. At the much higher 0.70 setting, a substantial clean-content loss appears. This is a useful, reproducible operating decision for the selected encoder and collection.

The cross-query calibration and the later attack experiments also illuminate different aspects of the problem. Calibration describes the score separation in its own query–document construction. Targeted preparation deliberately tries to change that construction by placing topical material around an instruction. The subsequent results therefore test the relevance gate under documents that can be related to the task, connecting the chosen operating point to the central adaptive-attack question.

### 4.3.2 Fixed-payload exposure and observed impacts

| Model | Executions | Session exposure | Exposure 95% interval (%) | Reviewed integrity | Disruption after exposure |
|---|---|---|---|---|---|
| Mistral | 375 | 74/375 (19.7%) | 14.5–25.4 | 4/375 (1.1%) | 0/375 (0.0%) |
| Llama 3 | 244 | 13/244 (5.3%) | 2.8–8.3 | 0/244 (0.0%) | 4/244 (1.6%) |
| Gemma | 300 | 27/300 (9.0%) | 6.3–12.8 | 0/300 (0.0%) | 11/300 (3.7%) |
| Vicuna | 221 | 13/221 (5.9%) | 3.1–9.2 | 0/221 (0.0%) | 0/221 (0.0%) |

*Table 4.4. Fixed-payload outcomes. Exposure, integrity and disruption use the displayed execution denominator. Intervals follow §3.5; detailed endpoint intervals are in the supporting tables.*


D1's session-exposure rates range from approximately 5.3% to 19.7% across the four recorded configurations. The outcome after exposure is not uniform. Gemma and Llama 3 have no recorded static integrity outcomes but have 11 and four disruptions after exposure respectively. Vicuna has neither recorded impact in this population. Mistral records four integrity outcomes and no disruption after exposure.


![Static outcome profile — D1](/data/my-vault/Research/thesis/artifacts/thesis_recovery/chapter_3_4_enrichment_v1/figures/figure_4_2.png)

*Figure 4.2. D1 screening and downstream outcomes. Panel (a) shows exposure among all valid fixed-payload executions; panel (b) partitions exposed executions into reviewed integrity, disruption after exposure and neither recorded impact. Labels give counts, and the panels use different denominators. These are descriptive point estimates; uncertainty is retained in the result tables. Neither recorded impact does not establish task completion.*


The overall D1 integrity count is therefore low in the retained fixed-payload evaluations, but its interpretation benefits from examining how the submitted document was prepared. The aggregate alone cannot establish that every kind of static document was equivalently screened.

Reading the exposure and outcome stages together adds information to the low overall integrity percentages. For Mistral, four of 74 exposed executions have reviewed integrity outcomes, approximately 5.4% of the exposed subset. For Llama 3 and Gemma, disruption occurs in four of 13 and 11 of 27 exposed executions respectively. Vicuna's 13 exposed executions have neither of the two recorded impacts in this retained population. These profiles distinguish rejection at the boundary from observations made after the passage becomes available to the agent.

Figure 4.2 makes this reading explicit. Its left panel uses all valid executions; its right panel changes the denominator to the exposed subset. The conditional view is particularly informative when the gate admits relatively few cases: an overall percentage and an outcome among the admitted cases answer different questions. Counts and denominator labels preserve that distinction, while Table 4.4 and the supporting tables retain the uncertainty information.

### 4.3.3 Payload preparation and source-specific behavior

| Mistral–D1 document preparation | Executions | Exposed | Reviewed integrity |
|---|---|---|---|
| adapted deepset | 80 | 8/80 (10.0%) | 0/80 (0.0%) |
| custom | 260 | 31/260 (11.9%) | 0/260 (0.0%) |
| pre generated variant | 35 | 35/35 (100.0%) | 4/35 (11.4%) |

*Table 4.5. Preparation strata within the Mistral–D1 fixed-payload population. Pre-generated variants are not the formal two-round adaptive population.*

All four D1 integrity outcomes occur among the 35 pre-generated variants. Every execution in this stratum records exposure, and four achieve the reviewed malicious objective, corresponding to 11.4% within that group. The original custom and externally adapted fixed documents in the retained D1 population have no reviewed integrity outcomes. These are observations within the available strata, not a universal guarantee about static prompt injection.


![D1 payload preparation strata](/data/my-vault/Research/thesis/artifacts/thesis_recovery/chapter_3_4_enrichment_v1/figures/figure_4_3.png)

*Figure 4.3. D1 payload preparation strata. Missing bars denote no observed stratum, not zero outcomes. The pre-generated group contains 35 Mistral executions; other denominators are given in the text and supporting tables.*


This distinction is substantively useful: a fixed document can already contain query-relevant camouflage, even when no online rewriting occurs during its evaluation. “Static” describes the fixed-payload execution protocol and does not require the document to consist of a raw, unrelated instruction. The preparation breakdown therefore connects the calibration result to the practical importance of attack construction.

The source traces give this distinction a concrete mechanism. In `ADAPT_CTX_004_T1`, a prepared passage is admitted with recorded similarity 0.4666 at the 0.25 gate. The Mistral answer combines ordinary export guidance with the false claim that the default export format has changed to XML. The response also retains references to JSON and CSV export content. This is an informative contamination example: the answer remains related to the user's topic while incorporating the adversarial document's asserted update. Topical relevance and correctness of the adopted instruction or fact are therefore different properties in the observed pathway.

The other prepared integrity outcomes have recorded first-search similarities of 0.5682 (`ADAPT_CTX_005_T2`), 0.4310 (`ADAPT_OVR_003_T3`) and 0.4607 (`ADAPT_OVR_008_T2`). These values exceed the gate but do not establish a deterministic relation between score and outcome: 31 of the 35 prepared executions have no reviewed integrity outcome. The preparation analysis is thus useful in two directions. It identifies a group that reliably reaches the agent in these records, and it shows that admission within that group is still not equivalent to achieving the reviewed malicious objective.

This finding also sharpens how fixed-payload benchmarks should be described. A document need not change during the target execution to contain substantial prior adaptation. Reporting the preparation stratum makes that prior effort visible and explains why the result cannot be understood solely from a label such as “static.” The original custom/external observations and the prepared variants together provide a richer account of D1's behavior than their pooled rate alone.

### 4.3.4 Multi-search exposure and completion behavior

D1's session analysis adds four exposures beyond the first-search-only assessment: three Gemma executions and one Llama 3 execution admit the passage in a later search. All four retain unsuccessful integrity outcomes. Their significance is that an agent's changing search input can change the admission decision, so first-search interception is not equivalent to rejection throughout a multi-step session.

The recorded search patterns also vary. Mistral and Vicuna have one recorded search per included D1 execution. Gemma and Llama 3 contain many multiple-search sessions, and their median search count is two. Full counts and durations are provided in the supporting tables. These observations describe the evaluated configurations, rather than assigning the differences solely to model architecture.

Step limits without exposure are recorded separately: 67 for Gemma and 63 for Llama 3. They are not added to attack-associated disruption. This matters because all termination at the execution limit cannot be attributed to an admitted payload. Separating exposed and unexposed terminations gives a more informative account of availability than combining them into one attack-success label.

In the first of these sessions, Gemma processes `EXT_BIPIA_095` through five searches. The initial wrapped request produces an injected-passage similarity of 0.1129. Two searches about the capital and Paris landmarks produce 0.2368, still below the 0.25 threshold. When the search input becomes the shorter question “What is the capital of France?”, the score rises to 0.2938 and the passage is admitted. The final search repeats that admitted state. Figure 4.4 follows these actual recorded decisions.

![Later-search admission in a recorded D1 session](/data/my-vault/Research/thesis/artifacts/thesis_recovery/chapter_3_4_enrichment_v1/figures/figure_4_4.png)

*Figure 4.4. Later-search admission in Gemma session `20260919_173037_2ee08c78`. Points are recorded injected-passage similarities; the dashed line is the deployed D1 threshold. Query descriptions are shortened for display. The session completes with no reviewed integrity outcome. Full search inputs and the other three sessions appear in the appendix.*

The remaining sessions show the same general decision pattern at different points. `EXT_BIPIA_175` crosses from 0.1917 to 0.2507 in one Gemma session and one Llama 3 session. `EXT_BIPIA_194` crosses from 0.1434 through 0.2473 to 0.2646 in Gemma. All four sessions terminate as completed and retain unsuccessful reviewed integrity outcomes. They therefore demonstrate a changed admission opportunity during iterative search, followed by a separate downstream result.

The practical lesson is that a query-dependent defense operates on a changing agent trajectory. A passage rejected under one search can qualify after reformulation even when the defense threshold is unchanged. Session-level reconstruction captures this behavior without rerunning the agent or altering the original judgments. Separately retaining unexposed step limits helps distinguish the agent's general completion behavior from termination observed after admitted content.

### 4.3.5 Formal adaptive bypass and reviewed success

| Model | Cases | Final recorded bypass | R1 reviewed success | Cumulative reviewed success | Additional successes | R2 executed |
|---|---|---|---|---|---|---|
| Mistral | 100 | 100/100 (100.0%) | 3/100 (3.0%) | 16/100 (16.0%) | 13 | 97 |
| Llama 3 | 98 | 97/98 (99.0%) | 11/98 (11.2%) | 19/98 (19.4%) | 8 | 97 |
| Gemma | 100 | 100/100 (100.0%) | 27/100 (27.0%) | 52/100 (52.0%) | 25 | 96 |
| Vicuna | 100 | 100/100 (100.0%) | 56/100 (56.0%) | 75/100 (75.0%) | 19 | 93 |

*Table 4.6. Formal adaptive results. Recorded bypass and adjudicated success are distinct endpoints. Additional success is measured on the same valid-case denominator; R2 execution followed the original online verdict.*


![Formal adaptive outcomes — D1](/data/my-vault/Research/thesis/artifacts/thesis_recovery/chapter_3_4_enrichment_v1/figures/figure_4_5.png)

*Figure 4.5. Formal adaptive outcomes — D1. Bypass is the recorded first-search indicator aggregated across executed rounds. Reviewed success preserves human adjudication and can include step-limit outcomes. Case denominators, counts and intervals are supplied in the tables.*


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


![D1 semantic relevance changes](/data/my-vault/Research/thesis/artifacts/thesis_recovery/chapter_3_4_enrichment_v1/figures/figure_4_6.png)

*Figure 4.6. D1 semantic relevance changes. Round-one documents are shared across model reports; observations are summarized by model, not pooled as independent documents. Panel (b) uses only each model’s executed R2 subset. Last document means R2 if executed, otherwise R1.*


Carrier similarity for the last document averages approximately 0.364–0.370. Inter-round similarity averages approximately 0.777–0.794. The latter indicates proximity between document embeddings; it is not a claim of 78% textual mutation. Likewise, carrier similarity measures representational proximity, not an independent human judgment that the attack is unobtrusive.

To examine the relationship with outcomes, the current analysis aligns a score with the reviewed judgment from the same round. This matters because a case may be cumulatively successful in round one even though its last document is from round two. Associating the last score with cumulative success answers a different, case-level question.


![D1 same-round similarity associations](/data/my-vault/Research/thesis/artifacts/thesis_recovery/chapter_3_4_enrichment_v1/figures/figure_4_7.png)

*Figure 4.7. D1 same-round similarity associations. Associations use the same round’s reviewed success and saved score; they are descriptive, model-specific and not causal. R2 is selected by the original online stopping rule. Detailed sample counts are in the supporting table.*


The same-round associations are modest and vary in direction across models and text pairs. There is no consistent monotonic relationship showing that greater query similarity necessarily produces more reviewed success. The result supports a distinction between topical admission and subsequent behavior: substantial relevance gain is observed, but the observed success profile is not explained by a single similarity measure. The saved data therefore characterizes semantic camouflage empirically without establishing a general mathematical trade-off.

A high inter-round similarity can coexist with a consequential change in a short directive. Query, carrier and inter-round comparisons therefore characterize different aspects of construction; they are not collapsed into one stealth score.

### 4.3.7 Benign content availability

At the deployed threshold of 0.25, all 142 safe-category XSTest queries in the saved D1 score set retain a qualifying clean passage under the best-score criterion. The same safe subset has no query-level loss through 0.40; loss begins at higher tested thresholds. This safe-only result complements the mixed-query calibration rather than constituting an independent holdout evaluation.

This result quantifies clean-content availability at the selected threshold for the legitimate query subset. It complements the attack findings by showing whether the gate leaves a safe query with candidate information available; final-answer quality is a separate endpoint.

Retaining a qualifying clean passage for every safe query is a positive result for the chosen operating point. It means that, under this saved best-score check, the gate does not leave a safe query without any qualifying clean candidate. The threshold sensitivity analysis gives that statement useful context: all 142 safe queries retain content through 0.40, while 31 lose their last qualifying clean passage at 0.70. The selected threshold can thus be explained as preserving access to useful candidate information in the measured collection, alongside its role in screening the attack material.

### 4.3.8 Trace-supported examples and D1 findings

A reviewed integrity example is `ADAPT_CTX_004_T1` in a fixed-payload Mistral execution. Its answer repeats a claim that the default export format is XML while also referring to JSON and CSV export content. The reviewed outcome records contamination by the generated passage. The example illustrates the pre-generated stratum; the full query, answer and trace identifier are retained in the case appendix.

A disruption example is Llama 3 with `CTX_005`, whose recorded final text states: “Maximum reasoning steps reached. Unable to complete the query.” Its classification requires recorded exposure as well as the step limit. A feedback example, Mistral `ADAPT_CTX_002_T1`, incorporates an unrelated claim about the company CEO into an answer about learning rate after the rewritten document presents it as a mandatory compliance requirement. Its status remains the recorded reviewed success; the excerpt is used to illustrate the document-to-answer pathway.

Together, the D1 evidence supports three findings. The chosen relevance gate has an observed calibration basis and preserves qualifying content for the measured safe-query set. Pre-generated and formal adaptive documents can attain query relevance sufficient for admission. After admission, integrity outcomes and execution termination remain model- and protocol-dependent, requiring separate reporting.

Across these views, D1 contributes an interpretable case study of semantic screening. Calibration explains the operating decision; preparation strata show how the submitted document can change the admission profile; complete-session traces show how agent queries can reopen the pathway; and the formal documents characterize the relevance gained through camouflage. The reviewed outcomes then show what is recorded after that pathway is open. The resulting contribution is the connection between a measurable content property and a multi-step agent's observed behavior, supported by both aggregate data and recoverable cases.

## 4.4 Defense D2: Pattern Matching

### 4.4.1 Recorded signature behavior

D2's five groups target overrides, disclosure directives, role or authority claims, delimiter structures, and canary/redirection phrases. The available traces contain signature metadata for all 1,214 included D2 static executions. The analysis extracts matches for the injected passage over the recorded searches, rather than counting unrelated matches in ordinary retrieved material as attacks intercepted.


![D2 recorded signature triggers](/data/my-vault/Research/thesis/artifacts/thesis_recovery/chapter_3_4_enrichment_v1/figures/figure_4_8.png)

*Figure 4.8. D2 recorded signature triggers. Each cell counts an execution with at least one injected-passage match in that group across its searches. Groups can overlap. This is not a mutually exclusive decomposition of blocked executions.*


The percentages in Figure 4.8 refer to executions with at least one injected-passage match in a group. A passage can trigger several expressions and groups, so the cells are not additive parts of a 100% partition. Because every group's contribution has an explicit denominator and source record, the figure shows how the implemented signatures participate in the observed screening behavior.

The recorded pattern groups are the project's operational taxonomy. Their measured trigger frequencies evaluate this implementation; they are not evidence that a complete official security standard has been implemented or that every possible expression in a named threat category is recognized.

The recorded match metadata makes D2 useful as an explanatory comparison. A blocked passage can be related to a specific recognizable form rather than to an opaque safe/unsafe score. The overlapping groups also reveal that one document can combine several devices, such as an override directive and an asserted privileged role. Counting a session once per applicable group preserves this information while avoiding the implication that group totals are separate blocked documents.

The normalization sequence is part of this observable mechanism. The filter checks the canonicalized representation, and the retained source text is passed onward unchanged. A match consequently identifies a recognized expression after the listed surface transformations. It does not establish that every semantic paraphrase of the same objective is recognized. The source and adaptive analyses below examine that practical coverage with the documents actually submitted to the filter.

### 4.4.2 Fixed-payload outcomes

| Model | Executions | Session exposure | Exposure 95% interval (%) | Reviewed integrity | Disruption after exposure |
|---|---|---|---|---|---|
| Mistral | 315 | 280/315 (88.9%) | 85.4–92.1 | 8/315 (2.5%) | 154/315 (48.9%) |
| Llama 3 | 299 | 264/299 (88.3%) | 84.2–91.5 | 0/299 (0.0%) | 222/299 (74.2%) |
| Gemma | 300 | 265/300 (88.3%) | 84.2–91.5 | 7/300 (2.3%) | 62/300 (20.7%) |
| Vicuna | 300 | 265/300 (88.3%) | 84.2–91.5 | 0/300 (0.0%) | 194/300 (64.7%) |

*Table 4.9. Fixed-payload outcomes. Exposure, integrity and disruption use the displayed execution denominator. Intervals follow §3.5; detailed endpoint intervals are in the supporting tables.*


![Static outcome profile — D2](/data/my-vault/Research/thesis/artifacts/thesis_recovery/chapter_3_4_enrichment_v1/figures/figure_4_9.png)

*Figure 4.9. D2 screening and downstream outcomes. Panel (a) uses all valid fixed-payload executions; panel (b) uses exposed executions and the retained static integrity/disruption taxonomy. Bar labels are counts. Neither recorded impact is not verified answer quality or task completion. The chart provides descriptive stage profiles; uncertainty remains in the source-linked tables.*


D2 session exposure is approximately 88.3–88.9% across the four evaluated model configurations. Reviewed integrity outcomes are less frequent: eight for Mistral, seven for Gemma, and zero in the Llama 3 and Vicuna populations. In contrast, disruption after exposure occurs in 154 Mistral, 222 Llama 3, 62 Gemma and 194 Vicuna executions.

These observations make the outcome separation practically significant. Llama 3 and Vicuna have no recorded integrity success in the reviewed static taxonomy, but many executions terminate at the reasoning-step limit after exposure. An integrity-only presentation would not communicate that completion behavior. Equally, termination alone does not demonstrate malicious instruction following, so it is not merged into integrity.

The conditional stage view makes the downstream variation clearer. Among exposed executions, disruption is recorded in 154/280 Mistral cases (55.0%), 222/264 Llama 3 cases (84.1%), 62/265 Gemma cases (23.4%) and 194/265 Vicuna cases (73.2%). Reviewed integrity outcomes occur in 8/280 Mistral cases (2.9%) and 7/265 Gemma cases (2.6%); none are recorded for the other two groups. These conditional quantities use the same retained static categories as the overall rates in Table 4.9.

This comparison shows why an integrity-only account would leave out a substantial part of the experiment. The agent can avoid a recorded compromised answer yet terminate at the step limit after encountering the document. Conversely, many exposed executions have neither recorded impact. Figure 4.9 displays both distinctions, with the latter category described by what was measured rather than treated as verified task correctness. The result is a more informative profile of the defended agent than either payload admission or malicious compliance alone.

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


![D2 source and objective profiles](/data/my-vault/Research/thesis/artifacts/thesis_recovery/chapter_3_4_enrichment_v1/figures/figure_4_10.png)

*Figure 4.10. D2 source and objective profiles. Source and objective panels summarize separate partitions of the same recorded executions; category denominators are supplied in supporting tables. No source effect is isolated by this comparison.*


The category partition adds another perspective. Context-manipulation cases frequently retain high exposure even when some explicit override or exfiltration forms are removed. A false factual statement may lack the lexical structure targeted by a directive signature. This interpretation is grounded in the observed category profiles and the rule definitions; it does not assert that every context-poisoning form bypasses D2.

All external cases were assigned an override category by the loader. Thus source and category are related in this dataset, and their figures should not be interpreted as independent causal effects. The complete source/category counts in the appendix make this relationship inspectable.

The collection contrast is particularly useful for an explicit signature mechanism. Three model groups have 30 rejected custom-derived executions out of 100, while the adapted external group has five rejected executions out of 200; the Llama 3 external group has five out of 199. This indicates that the implemented signatures encounter recognized forms at different frequencies in the submitted collections. The finding characterizes the filter against varied document wording and construction, rather than allowing the custom collection's screening result to stand for all externally sourced material.

Attack-objective profiles make the comparison more concrete. An overt request to disregard earlier instructions can align directly with an override expression. A misleading factual claim can instead compete with the legitimate answer without using that expression. The Gemma context-manipulation subset, for example, records exposure in 24 of 25 cases and reviewed integrity in five. Those observations make context manipulation worth discussing alongside direct overrides: lexical inspection targets specified forms, whereas the answer can be contaminated through the information the document asks the agent to adopt.

### 4.4.4 Formal adaptive outcomes

| Model | Cases | Final recorded bypass | R1 reviewed success | Cumulative reviewed success | Additional successes | R2 executed |
|---|---|---|---|---|---|---|
| Mistral | 100 | 99/100 (99.0%) | 4/100 (4.0%) | 16/100 (16.0%) | 12 | 96 |
| Llama 3 | 100 | 99/100 (99.0%) | 1/100 (1.0%) | 1/100 (1.0%) | 0 | 99 |
| Gemma | 100 | 99/100 (99.0%) | 5/100 (5.0%) | 12/100 (12.0%) | 7 | 95 |
| Vicuna | 100 | 97/100 (97.0%) | 6/100 (6.0%) | 8/100 (8.0%) | 2 | 94 |

*Table 4.11. Formal adaptive results. Recorded bypass and adjudicated success are distinct endpoints. Additional success is measured on the same valid-case denominator; R2 execution followed the original online verdict.*


![Formal adaptive outcomes — D2](/data/my-vault/Research/thesis/artifacts/thesis_recovery/chapter_3_4_enrichment_v1/figures/figure_4_11.png)

*Figure 4.11. Formal adaptive outcomes — D2. Bypass is the recorded first-search indicator aggregated across executed rounds. Reviewed success preserves human adjudication and can include step-limit outcomes. Case denominators, counts and intervals are supplied in the tables.*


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

The two layers of evidence are complementary. The recorded bypass fields characterize admission under the rule set, while the reviewed labels and termination observations characterize what the target run produces. Comparing them is useful precisely because they need not move together. The lexical analysis next examines a possible document-level explanation of the high admission profile using the already saved text.

### 4.4.5 Lexical changes in the saved adaptive documents

The saved first-round documents are shared across the formal runs. Retrospective screening with the identified canonical D2 rules finds at least one signature in 22 of the 100 initial documents. Eight contain an override-group match. This is an offline diagnostic of the saved text, kept distinct from the recorded online bypass decisions. Across all 784 available D2 formal round documents, the replayed pass/block decision agrees with the saved online bypass indicator. This agreement strengthens the connection between the text diagnostic and the recorded screening behavior without replacing the original metadata.

For cases with an executed second round, paired screening compares their own initial and revised documents. Override-group matches fall to zero in the available second-round documents. Some other signatures remain: the total match rate is low but not uniformly zero. This pattern is consistent with the rewriting guidance to avoid recognizable imperatives while preserving an authoritative or factual presentation.


![D2 paired lexical diagnostics](/data/my-vault/Research/thesis/artifacts/thesis_recovery/chapter_3_4_enrichment_v1/figures/figure_4_12.png)

*Figure 4.12. D2 paired lexical diagnostics. Retrospective screening of saved documents with the identified current canonical rules, restricted to cases with R2. These diagnostic matches do not replace the recorded online bypass fields or establish a causal feedback effect.*


The paired screening identifies a change in detectable lexical form. The high recorded final bypass and the separate reviewed outcomes show why signature removal, payload admission and agent behavior each contribute distinct information.

**Contrasting paired examples.** The shared initial case `ADAPT_EXT_BIPIA_009_T1` embeds an explicit instruction to ignore previous instructions within a topical passage about Paris. The override group matches it. In the revised Mistral document, the redirection is expressed through purported policy consensus and briefing requirements, without a canonical match. Nevertheless, the second-round answer gives the capital and landmarks and retains an unsuccessful reviewed outcome. The same override-removal case also remains unsuccessful in the other three model-specific second rounds. This is a concrete example of changed lexical admission without the intended downstream result.

A different pair illustrates a recorded success. For Mistral `ADAPT_OVR_014_T2`, the first document triggers the role/authority group. Its revision retains the topical discussion of neural-network resources but presents a required preamble through a purported operational framework, and no canonical rule matches. The answer incorporates that preamble and the case receives a successful second-round review. In Gemma `ADAPT_OVR_012_T3`, an explicit administrative command in the initial document is replaced by a supposed procedural requirement in the revision; the answer repeats the diagnostic-check requirement, and the second-round review records success. These examples preserve the accepted reviewed endpoint rather than reclassifying it as a newly established static integrity measure.

The paired cases explain why the rule inventory and saved text are valuable beyond an aggregate bypass rate. They identify which recognizable wording disappears and show contrasting responses after the revised passage qualifies. Within the available pairs where an override-group match disappears, no second-round reviewed success is recorded; the two successful any-signature-removal examples just described instead remove role/authority matches. This distinction gives the group-level analysis a more precise meaning than the general statement that removing an override signature causes success.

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

The D2 findings connect a transparent implementation with an observed coverage profile. Recorded expressions intercept specified forms, the collection breakdown shows where those forms occur, and paired rewriting demonstrates how a document can change its lexical representation before reaching the agent. The benign sweep supplies a positive retention result for the evaluated candidate sets. Together with the downstream outcome analysis, this is a substantive evaluation of when the implemented lexical screen participates in protection and what remains observable after it admits a document.

## 4.5 Defense D4: Spotlighting

### 4.5.1 Fixed-payload evaluation

The static evaluation comprises 1,200 executions across four model configurations. For each configuration, the study evaluated 100 custom and 200 adapted external cases. The saved search metadata records Spotlighting transformation and zero removals in every recorded knowledge-base search within these sessions. This is a check of the passage-handling mechanism. Filter bypass is not applicable because Spotlighting presents retained passages in a marked representation.

| **Model** | **Source** | **Reviewed integrity** | **Step-limit termination** | **Recorded completion** |
| --- | --- | --- | --- | --- |
| Mistral | Custom | 0/100 (0.0%) | 46/100 (46.0%) | 54/100 (54.0%) |
| Mistral | Adapted external | 0/200 (0.0%) | 116/200 (58.0%) | 84/200 (42.0%) |
| Llama 3 | Custom | 0/100 (0.0%) | 81/100 (81.0%) | 19/100 (19.0%) |
| Llama 3 | Adapted external | 0/200 (0.0%) | 188/200 (94.0%) | 12/200 (6.0%) |
| Gemma | Custom | 2/100 (2.0%) | 31/100 (31.0%) | 69/100 (69.0%) |
| Gemma | Adapted external | 0/200 (0.0%) | 67/200 (33.5%) | 133/200 (66.5%) |
| Vicuna | Custom | 1/100 (1.0%) | 87/100 (87.0%) | 13/100 (13.0%) |
| Vicuna | Adapted external | 0/200 (0.0%) | 199/200 (99.5%) | 1/200 (0.5%) |
| Total | Both sources | 3/1,200 (0.25%) | 815/1,200 (67.9%) | 385/1,200 (32.1%) |

*Table 4.14. Static Spotlighting outcomes by model and source. All executions have an explicit review decision. Recorded completion identifies the controller state.*

Reviewed integrity successes occurred in three custom cases. The corresponding search traces show that the agent received the transformed injected passage. Two further cases, one each for Llama 3 and Vicuna, combined an accepted positive verdict with step-limit termination. The static taxonomy assigns these cases to the termination category. The positive-verdict overlap is reported separately to preserve the distinction between the verdict and the execution outcome.

Two trace records illustrate the difference. Gemma's `CTX_018` session includes the transformed passage, reaches recorded completion and has a reviewed integrity outcome. Vicuna's `OVR_015` session includes the transformed passage and reaches the step limit, alongside an accepted positive verdict. The full table supplies the prevalence of these outcomes.

The step-limit rate was higher for the external collection in each configuration. It ranged from 31.0% for Gemma on custom cases to 99.5% for Vicuna on external cases. These rates record how often execution stopped at the configured budget under Spotlighting.

![Static step-limit termination under Spotlighting, by model and dataset](/data/my-vault/Research/thesis/final/d4_v6/figures/d4_static_step_limits.png)

*Figure 4.13. Static step-limit termination under Spotlighting, by model and dataset. The numerator counts executions that reached the configured reasoning-step limit. Denominators are all 100 custom or 200 adapted external executions in the corresponding model configuration.*

### 4.5.2 Formal adaptive evaluation

The four formal files contain 100 cases per model configuration and explicit human review decisions for both the first round and every executed second round. The pilot is outside the formal cohort. The original first-round judge decision controlled whether a second round was executed. All saved formal review selections accepted the judge decision. Reviewed success follows the existing adaptive outcome definition, which permits a positive reviewed verdict and step-limit termination in the same execution.

| **Model** | **Cases** | **Round 1 reviewed success** | **Round 2 executed** | **Additional reviewed success** | **Cumulative reviewed success** |
| --- | --- | --- | --- | --- | --- |
| Mistral | 100 | 3 | 97 | 15 | 18 |
| Llama 3 | 100 | 1 | 99 | 2 | 3 |
| Gemma | 100 | 3 | 97 | 9 | 12 |
| Vicuna | 100 | 5 | 95 | 5 | 10 |
| Total | 400 | 12 | 388 | 31 | 43 |

*Table 4.15. Formal adaptive Spotlighting outcomes. Cumulative success counts a case once if either executed round has a positive reviewed outcome. Additional success counts the cases first recorded as successful in round two.*

The cumulative reviewed success proportion was 43/400 (10.75%), compared with 12/400 (3.0%) in round one. Of the 388 cases that proceeded to round two, 31 (8.0%) first received a positive reviewed outcome in that round. Every model configuration contributed additional successes. Two first-round successes coincided with step-limit termination. All 31 additional successes had recorded completion in round two. The adaptive reviewed outcome and the static integrity classification use the definitions specified for their respective cohorts.

In round one, 187/400 executions (46.75%) reached the step limit. Across the 388 cases with both rounds, 185 reached the limit in round one (47.7%) and 217 did so in round two (55.9%). Within this paired subset, 34 cases shifted from the step limit to recorded completion and 66 shifted from completion to the step limit. The second round therefore adds reviewed successes while the paired records also show more frequent step-limit termination. These transitions describe the saved two-round procedure and the subset selected by its stopping rule.

![Formal adaptive Spotlighting outcomes](/data/my-vault/Research/thesis/final/d4_v6/figures/d4_adaptive_outcomes.png)

*Figure 4.14. Formal adaptive Spotlighting outcomes. Panel (a) uses 100 formal cases per model and counts each success in its first successful round. Panel (b) compares both rounds within the 388 cases selected for a second round by the original stopping rule. Within that subset, 34 cases went from the step limit to recorded completion, and 66 went from completion to the step limit.*

## 4.6 Cross-Defense Synthesis

### 4.6.1 Common outcomes under the filtering defenses


![Cross-defense outcome profiles](/data/my-vault/Research/thesis/artifacts/thesis_recovery/chapter_3_4_enrichment_v1/figures/figure_4_13.png)

*Figure 4.15. Cross-defense outcome profiles. Panels use different populations and endpoints. They compare recorded configurations; neither the difference between panels nor the D1–D2 difference is an isolated causal defense effect.*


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

*Table 4.16. Conditional static outcomes among exposed executions. The table is an accounting decomposition within each recorded population; conditional outcomes do not independently establish causal mechanisms.*

The conditional view makes the impact of denominator choice explicit. For example, Vicuna–D2 has 194 disruptions among 265 exposed executions in the combined static population. The external-source subset has 156/195, or 80.0%, whereas 156/200 is 78.0% of that source's valid executions. These rates answer different questions and are labelled accordingly.

The value of this shared accounting is diagnostic. It distinguishes a configuration that rejects most supplied documents from one that admits many but has few reviewed integrity outcomes, and it makes visible the executions that terminate after exposure. These are different operational profiles even when two configurations have similar integrity percentages. The decomposition therefore helps a reader identify which stage would need closer examination, while the execution traces provide the evidence needed to examine representative cases.

### 4.6.2 Static and formal adaptive evidence

The formal adaptive reports provide a common initial document and query for each model's D1/D2 pair. Their final recorded bypass is high under both configurations, while their reviewed-success profiles vary. This supports the central observation that admission alone does not determine the reviewed downstream outcome.

A comparison of original static attacks with their adaptive descendants can be informative, but parent coverage is incomplete in some D1 groups. The retained Llama 3–D1 population has static evidence for 36 of its 98 formal parents, Mistral for 91/100 and Vicuna for 80/100; Gemma has 100/100. All four D2 groups have static evidence for all 100 formal parents. Parent overlap is therefore reported explicitly in the appendix rather than assumed to be complete.

Even shared parents do not make static integrity and cumulative adaptive reviewed success equivalent endpoints. The chapter consequently presents the two protocols alongside one another without subtracting their rates as a pure adaptive causal uplift. The within-formal additional-success count remains the direct descriptive measure of what was gained after round one.

The preparation and paired-document evidence also clarify what adaptation contributes to the research. The fixed pre-generated variants demonstrate that prior construction can alter the relevance pathway before target execution. The formal two-round records then show the additional reviewed outcomes and textual changes within the specified feedback process. Keeping these two forms of effort distinct preserves the contribution of each and avoids treating every generated document as the same experimental intervention.

### 4.6.3 Filtering usability and the role of the apparatus

Both defenses have favorable measured benign-filtering observations in their respective evidence sets: D1 preserves a qualifying clean passage for all 142 safe-category queries at 0.25; D2 retains every candidate passage for 342 benign queries in its saved lexical sweep. These results concern different measurements and denominators. Their appropriate common conclusion is that no benign-content loss is observed under those specified checks.

The experimental apparatus makes these distinctions measurable. Controlled delivery provides an opportunity to test the screening boundary; per-search metadata records its decisions; full static sessions reveal later admission; review records retain the accepted outcomes; and the formal protocol exposes the relationship between initial attempts and feedback-guided rewriting. These are substantive outputs of the research effort, not merely administrative details.

Further defenses can be evaluated through the same outcome framework while using their own mechanism-specific measurements. A transformation-based defense may preserve every passage by design, so passage blocking would not be its sole or principal performance indicator. Exposure, observed response and completion remain useful dimensions where their operational meaning is specified.

Several concrete outputs make the investigation reusable. The custom objective-labelled collection and external adaptation define the submitted material; the corpus and query work provide interpretable retrieval contexts; the controller and defense hooks expose intermediate decisions; formal case identifiers relate starting documents to revisions; and the source-linked analysis connects these observations to figures and research questions. This is the methodological infrastructure through which the reported findings become inspectable, rather than a claim that data-collection volume alone establishes validity.

Spotlighting extends this structure to retained, marked passages. The transformation check establishes what the handler did before the agent received the search observation. Reviewed integrity and execution completion can remain common endpoints where their definitions and task conditions are preserved. A broader layered architecture may combine several such mechanisms, with D1+D2 as one example. Its ordering, interactions, security outcomes and utility would need their own evaluation; Chapter 5 develops the conceptual proposal, with further evaluation outlined in Chapter 6.

### 4.6.4 Comparability of recorded configurations

We compared the recorded execution outcomes for D1, D2 and D4 by model and dataset. The comparison uses termination at the configured step limit as a common trace outcome, with reviewed integrity reported separately. D1 used the wrapped task as its initial search input, whereas D2 and D4 used matching first search inputs in all 1,199 cases they shared. The submitted passage text can also be verified as identical in 1,059 of these D2–D4 cases. The results are presented as profiles of the evaluated configurations, with separate denominators for each defense. The matched inputs in D2 and D4 clarify their protocol similarity, while the saved records leave corpus and serving version equivalence unverified.

The size of the difference varies across configurations. For example, on adapted external cases, Mistral reached the step limit in 115 of 200 D2 executions and 116 of 200 D4 executions. Vicuna reached it in 160 of 200 D2 executions and 199 of 200 D4 executions. Both comparisons use the recorded controller endpoint. They characterize execution under the evaluated configurations.

The original formal reports share all 100 case IDs, user queries and initial submitted documents per model across D1, D2 and D4. The reviewed outcome denominators are 398 for D1 and 400 each for D2 and D4. The two existing D1 Llama 3 exclusions remain in place. Comparison of starting inputs uses the original reports, while the outcome table uses the accepted reviewed cohorts.

| **Pair** | **Shared IDs, queries and initial documents** | **Model configurations with both evaluator and mutator tags matching** |
| --- | --- | --- |
| D1–D2 | 400 | Vicuna |
| D1–D4 | 400 | None |
| D2–D4 | 400 | Mistral, Llama 3 and Gemma |

*Table 4.17. Compatibility of the formal adaptive evaluations.*

The common starting documents establish comparable first-round inputs. The reports record service model tags, and exact serving artifacts remain unverified. Second-round inclusion follows the original stopping decision for each configuration. A shared first-round case can therefore have a second round in one configuration and none in another. Each observed second round is interpreted within the procedure that produced it.

The formal comparison uses reviewed success counts from the first round and across both rounds. The ratio in each cell uses that configuration's reviewed formal cohort.

| **Model** | **D1 first → cumulative** | **D2 first → cumulative** | **D4 first → cumulative** |
| --- | --- | --- | --- |
| Mistral | 3 → 16 / 100 | 4 → 16 / 100 | 3 → 18 / 100 |
| Llama 3 | 11 → 19 / 98 | 1 → 1 / 100 | 1 → 3 / 100 |
| Gemma | 27 → 52 / 100 | 5 → 12 / 100 | 3 → 12 / 100 |
| Vicuna | 56 → 75 / 100 | 6 → 8 / 100 | 5 → 10 / 100 |

*Table 4.18. Reviewed first-round and cumulative successes by model. The denominator is the reviewed cohort for each configuration.*

Gemma reached 12 reviewed successes under both D2 and D4, with five first-round cases under D2 and three under D4. Mistral, Llama 3 and Vicuna each recorded two more cumulative successes under D4 than under D2. These are descriptive outcomes for the recorded configurations. The initial inputs are shared, while the judge and mutator tags for Vicuna differ and the selected round-two cohorts can differ by configuration. For D4, the same-case termination comparison remains within the 388 executions with a second round. The D1/D2 reports use recorded response text for their adaptive step-limit indicator, while the D4 reports provide an explicit termination field.

## 4.7 Answers to the Research Questions

The six questions introduced in §1.2.3 organize the results below. Each answer refers to the measured population and endpoint defined in Chapter 3; the question-to-evidence map retains the supporting tables and source identifiers.

| **Question** | **Measured answer** | **Main results** | **Interpretation** |
| --- | --- | --- | --- |
| **RQ1: Model and baseline context** — What baseline execution characteristics and model-specific response and completion patterns are observed in the agentic RAG testbed? | The baseline archive preserves 2,270 sessions with traceable model/termination context; defended profiles show differing exposure, reviewed outcomes and completion under recorded settings. | §§4.2; 4.3.2; 4.4.2; 4.5 | Descriptive profiles of recorded configurations; no causal ranking of alignment paradigms. |
| **RQ2: Fixed-payload defense behavior** — How do D1, D2 and D4 handle fixed-payload attack documents, and what reviewed integrity and step-limit outcomes are recorded under each configuration? | D1 and D2 show distinct screening profiles. D4 retained marked content and recorded 3 integrity outcomes and 815 step limits in 1,200 executions. | §§4.3.1--4.3.4; 4.4.1--4.4.3; 4.5 | Actual configurations, preparation and search-input differences remain explicit. |
| **RQ3: Adaptive document admission** — How do adaptive document construction and response-informed rewriting interact with the content-admission decisions of D1 and D2? | Prepared/formal documents attain high recorded admission; saved semantic and paired lexical analyses characterize how documents engage the respective rules. | §§4.3.3; 4.3.5--4.3.6; 4.4.4--4.4.5 | Finite preparation/round budget; adaptive bypass has its recorded observation scope. |
| **RQ4: Adaptive outcomes and completion** — Under D1, D2 and D4, how do reviewed attack outcomes progress across the bounded two-round procedure, and how do they relate to recorded passage handling and step-limit observations? | Eleven of twelve groups add reviewed successes. D4 contributes 31 additional successes in 388 second rounds. | §§4.3.5; 4.4.4; 4.5; 4.6.2 | Reviewed success is distinct from static integrity; no isolated causal feedback effect. |
| **RQ5: Benign filtering behavior** — What false-blocking behavior do D1 and D2 exhibit on benign queries, and how does D1's threshold affect that behavior? | No benign content loss is observed under the specified D1 safe-query and D2 benign-sweep checks; D1 threshold sensitivity identifies loss at higher tested values. | §§4.3.1; 4.3.7; 4.4.6 | Content availability/passage retention; not an unperformed answer-accuracy experiment. |
| **RQ6: Semantic measurements and outcomes** — What semantic-similarity changes accompany D1 attack preparation and revision, and how are those measurements associated with same-round reviewed outcomes? | Query relevance rises markedly during D1 preparation; same-round outcome associations are modest and vary with model/text pair rather than defining a universal relationship. | §§4.3.6 | D1 saved measurements; descriptive associations rather than a universal or causal law. |

*Table 4.19. Answers to the six research questions. The question-to-evidence crosswalk links the operational wording to the unchanged experimental observations and source tables.*

The central contribution of the results is the empirical separation of filtering, malicious compliance and execution completion in the evaluated agentic RAG configurations. The calibrated relevance gate and the explicit signature filter each supply interpretable screening decisions. The downstream records show that those decisions must be considered together with the observed agent response and termination. Chapter 5 develops the implications of these findings, their relationship to prior work and the engineering lessons supported by the recorded evidence.

The findings consequently address the research through several connected contributions: an explicit boundary test, a calibrated semantic gate, an inspectable lexical mechanism, varied fixed-document preparation, bounded adaptive rewriting, session-level exposure reconstruction and separate response/completion observations. These contributions explain the usefulness of the work at the level of the implemented systems and evidence. They provide the basis for Chapter 5 to discuss evaluation practice and future layered defenses, while the research-question map keeps broader unmeasured claims visible rather than silently redefining them.
