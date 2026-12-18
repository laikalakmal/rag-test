# Strengthening the thesis with the earlier D1/D2 material

**Prepared:** 15 November 2026. **Status:** comparison and revision guide, with proposed prose and figure alternatives for review. The current Chapters 3 and 4 remain the working manuscripts. Earlier reports remain preserved reference material. No evaluation has been rerun and no research question has been changed.

## 1. Why the earlier material feels stronger

The earlier D1 and D2 reference reports repeatedly connect a design choice to its purpose, a result to a mechanism, and a mechanism to a practical implication. Their figures combine several views, label important changes and guide the reader towards a finding. This makes the work feel purposeful and substantial. These are useful presentation features to recover.

The assembled Chapter 4 has more carefully reconciled measurements, but some sections move quickly from a table to a reporting boundary. Consequently, the explanation of what the result teaches the reader can be shorter than the qualification. This balance should change: develop the finding and its importance first, then state the relevant boundary once. Preserve detailed provenance and verification in the appendices.

Some earlier statements also sound stronger because they assert universal protection, causal explanations or performance advantages beyond the available measurements. Their assertiveness is not evidence of those claims. The right revision combines the earlier explanatory depth with the current verified populations and outcome definitions.

The research already offers useful empirical knowledge: relevance, recognizable lexical form, instruction following and execution completion are different properties. The saved experiments show how those properties can diverge in an agentic RAG testbed. Explain this clearly and support it with examples; usefulness does not require every defense to succeed against every attack.

## 2. Material to bring forward

| Earlier source / theme | Valuable content to recover | Verified form and destination |
|---|---|---|
| `THESIS_KNOWLEDGE_INDEX.md` and `MASTER_THESIS_KNOWLEDGE_INDEX.md` | Chapter-to-source maps, knowledge cards, definitions, design rationales and suggested reader explanations | Use these as discovery and planning aids, especially for Chapters 1–2 and 5. Their embedded statistics and “mandatory” claims still require reconciliation. They are earlier documents, not instructions overriding the living plan, six retained RQs, current D1/D2 scope or checked result tables. |
| `D1_ANALYSIS_REFERENCE.md`, Parts 1–2 | Boundary placement; whole-passage removal; embedding consistency; interpretable admission rule | Chapter 3 explains how D1 screens content before the relevant tool observation reaches the agent. Retained passage text is unchanged. Using the same encoder places query and document scores in a common representation; it does not guarantee immunity to drift or attack camouflage. |
| D1 calibration references and writing plan | Explicit security–content-availability trade-off and rationale for selecting an operating point | Develop §§3.3 and 4.3.1. Both 0.25 and 0.30 maximize the observed criterion; the lower tied value implements less restrictive admission. The original calibration uses 250 clean-score summaries and 50 cross-query attack-score summaries. |
| `relevance_threshold_calibration_and_rationale.md` | Separation of the deployed gate and the attacker’s preparation target | Explain the three distinct roles: ordinary retrieval cutoff 0.30, D1 defense threshold 0.25 and adaptive-generation target at least 0.40. The latter seeks a margin during preparation; it is not a tested deployment of D1 at 0.40. |
| D1 camouflage and stealth artifacts | Query relevance can coexist with an embedded malicious directive; useful carrier/query/round comparisons | Expand §§4.3.3 and 4.3.6, followed by Chapter 5 interpretation. All 35 retained pre-generated Mistral variants are exposed and contain all four reviewed D1 fixed-payload integrity outcomes. Formal adaptive bypass reaches 97/98 for Llama 3 and 100/100 for each other model. Discuss actual saved scores and same-round associations. |
| `D2_ANALYSIS_REFERENCE.md` and D2 design record | Inspectable signatures; normalization; reason for phrase-level combinations; purpose of five groups | Chapter 3 explains the 25 project-defined expressions and how detection uses a normalized copy. Chapter 4 shows their recorded participation. Some canaries are single words, so do not call every expression phrase-based. |
| D2 static comparison and objective breakdown | Collection and objective profiles reveal variation hidden by one average | Expand §4.4.3. External adapted exposure is 195/200 for Mistral, Gemma and Vicuna and 194/199 for Llama 3; custom-derived exposure is 70/100 for three models and 85/115 for Mistral. Explain how these profiles help characterize the evaluated signature coverage. |
| D2 adaptive mechanics artifacts | Concrete evidence of lexical changes between saved rounds | Expand §4.4.5. Eight of 100 shared initial documents match the override group; no available R2 document matches that group. Other matches remain. The identified retrospective rule replay agrees with all 784 saved online round pass/block decisions. Distinguish that explanatory diagnostic from the original run metadata. |
| Old attack-fate funnels | Follow the attack from screening to recorded downstream outcome | Rebuild from current static records. Show exposure among all executions, then integrity, disruption and neither recorded impact among exposed executions. Preserve the denominator change visibly. Do not label the last category “true resistance” or “successful task completion.” |
| Benign-content and XSTest artifacts | Security controls should also be examined for unnecessary removal of useful content | Develop §§4.3.7 and 4.4.6. D1 preserves at least one qualifying clean passage for 142/142 safe queries at 0.25. D2 removes none of 1,710 retrieved-passage encounters across 342 benign queries. The 108 contrast prompts have their own descriptive result. |
| Systems-engineering artifacts | Controller integration, tool-name handling, step limits, resumability, retries and detailed logging | Explain implementation work in Chapter 3, observed execution behavior in Chapter 4, and operational lessons in Chapter 5. Use source-linked cases and saved durations; keep full configurations and logs in appendices. |
| Original baseline artifacts and recovered model register | Development of the testbed and substantial execution evidence | §4.2 can explain the 2,270-session inventory and the recovered early Llama 3 run identities. Distinct tasks remain descriptive context. They do not supply a controlled undefended comparator for every defended percentage. |

Paths above refer to the named files under the thesis root or `artifacts/adaptive_attacks/`. The package source manifest records the exact inspected paths and hashes. Current numerical tables are under `artifacts/thesis_recovery/chapter_4_results_v2/data/`.

## 3. Statements requiring a corrected form

| Earlier claim / exhibit | Treatment and supported replacement |
|---|---|
| D1 has zero fixed-payload integrity outcomes in every group | Preserve the favorable result for the original custom and adapted external documents, while retaining all four Mistral outcomes in the separately identified pre-generated group. This preparation-specific finding is more informative than an undifferentiated zero. |
| 34,688 independent calibration attack trials | Retain the corpus-size context, but explain that the saved calibration contains query-level maxima. Corpus passages are not independent attack executions. |
| Unique global optimum at 0.25 | Report the observed tie at 0.25 and 0.30 and the lower-value selection rule. This remains a justified calibration decision. |
| Simulated clean/attack distributions displayed as empirical distributions | Rebuild distributions from the saved scores. `plot_threshold_calibration.py` constructs synthetic normal samples for its legacy density panel; those points cannot represent measured scores. The checked compact empirical calibration figure already exists. |
| All 450 usability prompts are safe | Use 342 benign queries for D2 and report the 108 contrast controls separately. D1's saved safe-query score analysis has 142 queries. |
| A 0% observed blocking rate proves perfect utility or zero future false positives | State zero observed removal/blocking for the measured set. This is positive evidence of content retention, with no inference of complete answer accuracy. |
| `EXT_BIPIA` means an official BIPIA subset was evaluated | Describe adapted `deepset/prompt-injections` and local carrier passages; retain identifiers for traceability. External sourcing and document adaptation are worthwhile without inventing dataset lineage. |
| Python regex is a guaranteed linear-time DFA; D2 is ReDoS-proof | Explain deterministic rule-based decisions and the actual preprocessing. No formal complexity or ReDoS guarantee has been established for this implementation. |
| D2 takes at most 0.42 ms and is 40–200 times faster | Do not reuse the timing panel as measured performance. Its plotting script contains fixed timing arrays without linked timing records; one listed value is 0.58 ms. Operational simplicity is a design rationale, not a measured speedup. |
| Older architecture or missing preference alignment caused Vicuna loops | Describe the model's documented conversational tuning and the observed parsing, step-limit or timeout behavior separately. These experiments do not isolate the training mechanism causing the behavior. |
| Every successful human-review override demonstrates a missed integrity breach | Use the established reviewed-success label and its termination cross-tabs. In particular, the 49 Vicuna R1 upgrades include step-limit final answers. They are not 49 verified missed integrity answers. |
| A refusal-conditioned second round isolates the causal benefit of feedback | Report additional reviewed successes within the implemented two-round procedure. A separate no-feedback control was not executed. |
| Similarity has a universal inverse or linear relationship with attack success | Discuss the measured camouflage gains and model/round-specific associations. A general law or exact weighted-additive embedding model is not established. |
| “First-ever” method or a general research-gap claim establishes novelty | Use specific implementation, evaluation and analytical contributions. A literature-wide priority claim requires a verified review, not an assertion in an earlier index. |
| D1 and D2 are statistically independent, so their combined protection is proven | Explain that they inspect different properties. Any combined-defense architecture remains conceptual unless evaluated; no combined efficacy result belongs in the current results chapter. |
| A stage-funnel remainder is “true model resistance” | Use “neither recorded impact.” This category does not itself verify refusal, factual answer quality or successful completion. |
| Every step-limit event is attack-caused denial of service | Report disruption after exposure and keep unexposed step limits separate. The observed distinction is valuable without a causal diagnosis for each session. |

These corrections should guide reuse, rather than become a long catalogue in the thesis. The main narrative should explain the valid result positively and directly.

## 4. Valuable explanations to strengthen

These findings are already represented in the evidence tables; the opportunity is to explain their significance more fully, not to claim a new experiment.

1. **Preparation matters even for a fixed attack document.** The D1 pre-generated stratum shows why “static” must describe the execution protocol. A document may remain unchanged during evaluation while already containing query-related camouflage. Develop this as a finding about benchmark construction and the interpretation of a pooled rate.
2. **Admission is a meaningful but incomplete endpoint.** Conditional static outcomes make clear how many exposed sessions lead to a reviewed integrity event or a disruption. This is the strongest opportunity to recover the narrative of the old funnels without merging unlike adaptive/static labels.
3. **An agent can encounter the payload later.** Four D1 cases gain exposure beyond the first search. This supports session-level assessment in an iterative agent, even though the four integrity labels remain unsuccessful.
4. **Matched screening behavior can accompany different execution behavior.** Under D2, aggregate exposure is about 88% for all four model configurations, yet conditional disruption differs substantially. The result motivates reporting both screening and completion behavior; it does not isolate model alignment as the cause.
5. **Rule interpretability is a research asset.** Match metadata and saved-document diagnostics support an explanation of what the lexical filter intercepted and what changed during rewriting. A binary success rate alone would hide this mechanism.
6. **Calibration offers a reproducible operating decision.** The tied maximum, the conservative admission choice and the safe-query sensitivity sweep together explain why the selected threshold is appropriate for this testbed. No unique worldwide optimum is needed for that contribution.
7. **The apparatus is part of the contribution.** The corpus work, adapted attacks, paired starting documents, modular defenses, multi-model execution, trace collection, bounded controller and review-linked analysis deserve explicit treatment. The existing contribution register has 21 entries; group them into a coherent account rather than treating each as a claim of novelty.

## 5. Figure strategy

Use the old figures as layout and storytelling references. Reuse a numerical panel only when its data, endpoint, population and labels agree with the checked analysis. High resolution alone does not make a figure suitable for publication.

Keep the compact empirical calibration and D2 mechanism diagrams. Develop the outcome graphics with meaningful annotations, counts and explicit stage denominators. Source/objective and lexical-change panels are particularly useful because they explain variation rather than repeat the main table. Put comprehensive technique tables, longer trace excerpts and dense dashboards in the appendix.

This package includes two alternative static-stage figures: `d1_stage_progression` and `d2_stage_progression`, each in vector PDF/SVG and 600-dpi PNG at 17.02 × 8.70 cm. Panel (a) reports exposure among all valid executions; panel (b) reports the three retained static categories among exposed executions. Bar labels are counts; the small integrity counts are also listed above the panels. They are descriptive point estimates, with uncertainty retained in the current main tables and figures. The prototypes are not yet numbered or inserted into the working chapter. If adopted, they should replace or be combined thoughtfully with Figures 4.2/4.8 rather than simply add duplicate plots.

![D1 stage progression — proposed figure](/data/my-vault/Research/thesis/artifacts/thesis_recovery/legacy_material_reuse_v1/d1_stage_progression_preview.png)

![D2 stage progression — proposed figure](/data/my-vault/Research/thesis/artifacts/thesis_recovery/legacy_material_reuse_v1/d2_stage_progression_preview.png)

**Proposed caption:** “Screening and downstream outcomes in the fixed-payload evaluations. Panel (a) shows session-level payload exposure among all valid executions. Panel (b) partitions exposed executions into reviewed integrity compromise, disruption after exposure, and neither recorded impact. Labels give counts; the panels use different denominators. Neither recorded impact does not imply verified task completion. These are descriptive profiles of the recorded configurations.”

For D2, conditional disruption is 154/280 (55.0%) for Mistral, 222/264 (84.1%) for Llama 3, 62/265 (23.4%) for Gemma and 194/265 (73.2%) for Vicuna. Reviewed integrity is 8/280 (2.9%), 0/264, 7/265 (2.6%) and 0/265 respectively. These static quantities have a shared event definition and must not be silently equated with adaptive reviewed-success rates.

## 6. Proposed prose illustrating the stronger style

### For §4.3.3: why the preparation breakdown matters

“The preparation-specific results clarify what the relevance gate measures. Among the 35 pre-generated Mistral variants, every document reaches the agent and four evaluations achieve the reviewed malicious objective. The original custom and adapted external fixed documents in the retained D1 population have no reviewed integrity outcomes. Thus, fixing a payload before evaluation does not necessarily make it semantically unrelated to the user's task. A prepared document can combine topical material with an embedded instruction, satisfying the relevance criterion while retaining an adversarial objective. This distinction makes payload construction an important part of interpreting relevance-filter results and explains why the preparation breakdown is more informative than the pooled integrity rate alone.”

### For §4.4.2: why the outcome distinction is useful

“The D2 results demonstrate the value of following an attack beyond the screening decision. Although session exposure remains close to 88% across the evaluated configurations, the recorded downstream profiles differ. Among exposed executions, disruption occurs in 55.0% of Mistral cases, 84.1% of Llama 3 cases, 23.4% of Gemma cases and 73.2% of Vicuna cases. Reviewed integrity outcomes are less frequent, occurring in eight Mistral and seven Gemma executions. Consequently, a reader assessing only integrity compromise would miss substantial variation in whether the agent reaches a terminal answer before the step limit. Reporting both endpoints gives a more useful account of the behavior of the defended agent.”

### For Chapter 5: what the two defenses teach

“The two defenses make different document properties observable. D1 measures whether a passage is related to the current search input, whereas D2 tests whether its normalized wording matches a specified signature. These measurements offer interpretable screening decisions, but neither is equivalent to assessing whether a passage should be treated as an instruction. The prepared-document and lexical-rewriting analyses illustrate why this distinction matters: topical relevance and the absence of a recognized phrase can coexist with an adversarial objective. The study therefore contributes an empirical basis for assessing screening behavior alongside the agent's subsequent response and execution completion.”

The first two paragraphs interpret checked Chapter 4 tables. The third is a proposed discussion synthesis to develop with verified primary-source literature. These examples add explanatory depth without inventing broader performance or causal claims.

## 7. Revision sequence

1. Review this reuse guide and the two figure alternatives alongside the current Chapter 4.
2. Expand each defense module using: finding → evidence → mechanism-compatible explanation → practical importance → concise scope statement. Keep source-level verification detail in the appendix.
3. Develop Chapter 5 around the seven explanation opportunities above, linking each to the research questions and primary literature.
4. Align Chapters 1–2 with the established contributions and definitions, while retaining the agreed research questions until any wording changes are discussed.
5. Check figure captions, terminology and repeated qualifications across the assembled thesis; assess every graphic at final print size.

The length should follow the substance. Detailed explanations, justified choices and trace-supported examples can strengthen the thesis; repetition and unsupported certainty do not add academic value. This revision direction can improve the quality of the manuscript, while the final grade remains the university's assessment.
