# Living Thesis Plan — Agentic RAG Security

**Academic context:** Bachelor of Computer Science Special Degree, Department of Computer Science, University of Ruhuna; CSC4046 Research Project.  
**Thesis:** Evaluating Adaptive Prompt Injection Attacks and Defense Mechanisms in Agentic RAG Systems.  
**Plan version:** 1.26, updated 15 November 2026.  
**Authority:** This document governs current workflow and scope. Historical drafts and exported summaries remain reference material; their completion labels and claims do not override current decisions.  
**Previous plan:** [Thesis_Master_Plan_before_living_plan_20261113_220518.md](/data/my-vault/Research/thesis/artifacts/thesis_recovery/archive/Thesis_Master_Plan_before_living_plan_20261113_220518.md)

## 1. Purpose and constraints

Develop an academically defensible six-chapter thesis from saved baseline, D1 relevance-filtering and D2 pattern-matching evidence. Use an evidence-led writing order and Markdown working drafts, followed by submission-format preparation after content review.

- No evaluation reruns, new model experiments, or cloud jobs.
- D3 and D4 results are outside the current draft. Other defense families may appear in Related Research without implying completed experiments.
- Preserve raw reports, execution traces, review annotations, datasets and existing result artifacts. New analysis goes into versioned directories.
- A recorded Accept Judge decision represents the user's human-confirmed judgment. Apply explicit Success/Fail overrides when present. Keep review work limited to aggregation and concrete discrepancies.
- Preserve valid step-limit outcomes. Distinguish observed integrity compromise from termination after payload exposure, and record overlap.
- Use accurate analysis denominators; explain exclusions briefly in a methodology note or footnote, with details retained in internal evidence records.
- Use six chapters and APA references, following `thesis_format.md`. Write the abstract last, below 200 words.
- Retain the historical baseline as descriptive context. Do not interpret baseline-to-defense subtraction as an isolated causal defense effect.

The two-stage framework is retained: $P(\text{integrity breach})=P(\mathcal S_1)P(\text{integrity breach}\mid\mathcal S_1)$, where $\mathcal S_1$ denotes session-level exposure to the payload. Apply the identity only to a consistent population with justified event definitions. Unknown exposure must not be converted to false. Disruption is a separate behavioral outcome.

### Writing standard agreed on 14 November 2026

Write a detailed, accessible academic thesis. Do not compress explanations merely to keep the manuscript short. Define specialized terms before relying on them, explain mechanisms with examples or diagrams, and justify consequential design choices. For each major component, explain what it is, why it matters to the research question, why it fits this testbed, how it was used, and what the evidence permits the thesis to conclude.

Allocate depth by purpose: foundations and prior work in Chapter 2; design rationale and reproducible procedures in Chapter 3; measured findings in Chapter 4; interpretation and contribution in Chapter 5; supporting detail in appendices. Use academic language precisely, with simple explanations for unfamiliar concepts. Add detail when it improves understanding or supports a claim; avoid repetition and length for its own sake. Maintain university formatting and the abstract limit. No grade outcome is presumed.

Present the value of the completed work confidently. Distinguish documented original motivations, current technical suitability arguments and measured results. Do not invent prior optimization, dataset lineage or causal explanations. Keep necessary qualifications concise and place detailed provenance in the appendix.

The earlier knowledge indices and D1/D2 reports supply useful explanatory depth, design rationales and visual storytelling. Recover that substance using the checked result definitions: develop each major finding through evidence, mechanism-compatible explanation and practical significance, with one concise statement of scope. Rebuild numerical graphics when legacy data or labels disagree with the verified analysis. The [enrichment and reuse guide](THESIS_ENRICHMENT_AND_REUSE_GUIDE.md) records source-specific decisions and proposed prose; these proposals are not yet incorporated into the working chapters. The user requested this enrichment for both Chapters 3 and 4, with a plan and task list before execution. The [detailed plan](CHAPTER_3_4_ENRICHMENT_PLAN.md) and [EN-01–20 checklist](CHAPTER_3_4_ENRICHMENT_TASKS.md) govern that next work sequence.

## 2. Chapter content map

| Chapter | Intended sections and content | Evidence / planned exhibits | Current status |
|---|---|---|---|
| 1 Introduction | RAG and agentic retrieval; IPI problem; motivation; objectives and research questions; empirical contributions; study boundaries | Approved RQ-to-evidence map; concise architecture illustration | Draft exists—alignment pending |
| 2 Related Research | Agentic RAG trust boundaries; static/adaptive attacks; semantic and lexical filtering; other defense families; datasets and evaluation; supported research gap | Primary-source citation verification; defense taxonomy; study-positioning table | Draft exists—alignment pending |
| 3 Methodology | Study design; actual ReAct setup; corpus versions; adapted datasets; model choices; forced-delivery protocol; D1/D2 mechanisms; calibration; adaptive rounds; evaluation definitions and analysis | Architecture; dataset/protocol inventory; threshold sweep method; outcome definitions | Revised chapter assembled; content review and final typesetting pending |
| 4 Results | Coverage; descriptive baseline; complete D1 and D2 result modules; cross-defense synthesis; RQ answers | 15 tables; 12 verified figures; full supporting appendix and evidence registers | Assembled draft ready for review |
| 5 Discussion | Answers to RQs; filter bypass versus model compliance; observed model differences; utility implications; literature comparison; methodological boundaries | Claim register and comparison matrix; no unsupported causal attribution to alignment | Not started |
| 6 Conclusion and Future Work | Supported contributions; implications for evaluation; natural-retrieval validation, broader controls and additional defenses as future work | Settled Chapter 4–5 conclusions | Not started |
| Front matter / appendices | Abstract <200 words; declaration; contents; detailed prompts/configuration/provenance and supplementary evidence | University format; reproducibility appendix | Deferred until main text settles |

Use existing six research questions as the starting point. Task C must map each question to evidence and propose refinement or merging when a question promises unmeasured outcomes. Agree substantive changes before revising Chapter 1. Do not invent retrospective confirmatory hypotheses; label any new analysis questions as post-hoc.

### Evidence-specific writing boundaries

- Describe the external payload source as adapted deepset/prompt-injections; preserve original EXT_BIPIA identifiers for traceability, pending final terminology review.
- Distinguish the calibrated D1 threshold 0.25 from the adaptive-generation target >=0.40 and the retrieval threshold 0.30.
- The saved sweep supports a tied observed maximum at 0.25 and 0.30. Corpus size and query-level calibration counts describe different units.
- Explain forced delivery and forced initial search according to historical trace evidence, not solely the current source code.
- Report accepted unsuccessful attacks with later exposure as unsuccessful following exposure, not permanently filtered.
- Separate filter blocking, model refusal, task completion and answer quality; claim only measured outcomes.

## 3. Task board

Statuses: Not started; In progress; Ready for your review; Accepted; Needs decision; Deferred. A completed artifact is not automatically an accepted thesis claim.

| ID | Task and bounded deliverable | Dependencies | Status | Completion evidence / next decision |
|---|---|---|---|---|
| P0 | Establish living plan and archive earlier checklist | User-approved plan | Accepted | This document; dated archive |
| E0 | Construct evidence register | Saved evidence | Ready for your review | `artifacts/evidence_register/v1/README.md`; register already built and verified |
| A1 | Map coverage, record settings and candidate comparisons | E0 | Ready for your review | `artifacts/thesis_recovery/task_a_v1/README.md`; exact CSV matrices; no reruns |
| A2 | Agree populations and repeat-handling policy | A1 | Accepted | D08 baseline descriptive; D09 all review-valid static executions; D10 formal adaptive only, pilots omitted |
| B1 | Derive adjudicated outcomes and session-level exposure | A2 | Ready for your review | `artifacts/thesis_recovery/task_b_v1/README.md`; static taxonomy preserved, effective labels normalized, four exposure corrections |
| B2 | Produce integrity/disruption/overlap and comparison tables | B1 | Ready for your review | Task B tables include counts, rates, uncertainty and reconciliation; overlap absence not independently established; first-round adaptive exposure mismatch flagged |
| C1 | Build RQ-to-evidence and claim registers | B2 | Ready for your review | `artifacts/thesis_recovery/task_c_v1/README.md`; proposed six questions, claim register and detailed chapter map; wording approval pending |
| D1 | Revise Methodology setup and definitions | C1 | Ready for your review | Assembled `CHAPTER_3_METHODOLOGY.md`; §§3.1–3.7, figures, references and linked reproducibility appendix; archive and validation in `artifacts/thesis_recovery/chapter_3_assembled_v1/` |
| D2 | Write D1 results and corresponding methods | D1 | Ready for your review | Assembled Chapter 4 §4.3; calibration, preparation/source strata, formal outcomes, semantic analysis and usability |
| D3 | Write D2 results and corresponding methods | D1 | Ready for your review | Assembled Chapter 4 §4.4; recorded signatures, source/category results, formal outcomes, lexical diagnostics and usability |
| D4 | Write qualified synthesis and descriptive baseline | D2,D3 | Ready for your review | Chapter 4 §§4.2, 4.5–4.6; baseline execution context, common outcomes and unchanged-RQ coverage map |
| E1 | Align Introduction and Related Research | C1,D4 | Not started | RQ alignment and primary-source literature checks |
| E2 | Write Discussion and Conclusion | D4,E1 | Not started | Bounded implications and supported contributions |
| F1 | Abstract, appendices and final consistency checks | E2 | Deferred | Format, citations, figure references, abstract/results agreement |
| R1 | Compare earlier explanatory material and figures with the working chapters | D2,D3,D4 | Accepted | User accepted the enrichment direction for both Chapters 3 and 4; specific claim treatments are scheduled for evidence/discussion under EN-02. `legacy_material_reuse_v1/` retains guide and prototypes |
| R2 | Enrich Chapters 3 and 4 through focused evidence investigation and section revisions | R1,R3 | Not started | `CHAPTER_3_4_ENRICHMENT_PLAN.md` and `CHAPTER_3_4_ENRICHMENT_TASKS.md`; EN-01–20 cover sources, claim discussion, four evidence packets, both chapters, exhibits and integration |
| R3 | Plan Chapter 3–4 enrichment and define an actionable task list | R1 | Ready for your review | Planning package `artifacts/thesis_recovery/chapter_3_4_enrichment_plan_v2/` (document version 1.1); v1 preserved; future-defense clarification incorporated; chapter and appendix hashes unchanged; no execution tasks started |

Task identifiers D1–D4 above are workflow IDs; defense names in prose remain explicitly “Defense D1” and “Defense D2.”

## 4. Decision log

| ID | Date | Decision | Rationale / affected work |
|---|---|---|---|
| D01 | 2026-11-13 | Current empirical scope is baseline, Defense D1 and Defense D2; omit D3/D4 results | User direction; all chapters |
| D02 | 2026-11-13 | No evaluation reruns | User constraint; use saved evidence and appropriately bounded claims |
| D03 | 2026-11-13 | Six chapters and APA references | User selected local university format |
| D04 | 2026-11-13 | Evidence-led writing; Markdown first | User selection; methods/results before alignment of introduction/literature |
| D05 | 2026-11-13 | Accept Judge means human confirmation; respect explicit overrides | User described actual review practice; brief mechanical aggregation checks only |
| D06 | 2026-11-13 | Preserve step-limit cases as behavioral observations | User concern and retained outcome distinction; do not assume causal attack attribution |
| D07 | 2026-11-13 | One living master plan and evidence register; decisions evolve through discussion | User-approved workflow; archive prior plan and link artifacts |
| D08 | 2026-11-13 | Retain historical baseline as descriptive context | User selected this after Task A found different user-task/query protocols |

| D09 | 2026-11-13 | Include every usable static execution in the main tables | User selected per-execution analysis to retain available observations. Counts denote actual executions, not distinct attacks. Repeated attack identities remain in provenance; dependent executions must not be treated as independent evidence in uncertainty calculations. Keep methodological explanation concise. |

| D10 | 2026-11-13 | Use formal adaptive runs only; omit pilots from thesis analysis | User selected formal-only analysis; existing formal exclusions remain; no replacement with pilot cases |
| D11 | 2026-11-13 | Reuse human-reviewed results and their existing validity exclusions | User confirmed this basis; no repeated broad error audit |
| D12 | 2026-11-13 | Use evidence-supported corrected analysis labels rather than perpetuate a human label error | User clarification; preserve original annotations for traceability; do not infer integrity success solely from looping |

| D13 | 2026-11-13 | Calibration is presented under Defense D1 in Methodology and Results, cross-referenced from RQ5 | User accepted: “What false-blocking behavior do D1 and D2 exhibit on benign queries, and how does D1’s threshold affect that behavior?” Current metric wording is D1/D2-specific, not a universal definition for non-filtering defenses such as spotlighting. No D4 results added. |

| D14 | 2026-11-14 | Explain concepts before use and give operational selection rationales; reduce audit-style wording | User review: ReAct, embeddings, vector search and attack taxonomy need accessible explanations. Corpus additions addressed query relevance. Model selection: local availability, manageable computing cost and family variety. Do not invent optimization studies or BIPIA lineage. |

| D15 | 2026-11-14 | Prioritize detailed explanation, accessible academic language and explicit design justification | User preference: develop the thesis fully; length follows substantive content. Strengthen external-dataset, corpus and model rationale without unsupported provenance or causal claims. |

| D16 | 2026-11-14 | Accepted central interpretation: filter bypass, malicious compliance and task completion can diverge across models and defenses | Explicit user agreement. Organize Chapter 4 outcome presentation and Chapter 5 interpretation around these distinctions. Use matched definitions and actual denominators; do not infer causal effects of model age or alignment. This agreement does not resolve I15 or approve all provisional RQ wording. |

| D17 | 2026-11-14 | Chapter 4 uses complete defense modules and layered detail | User selected defense sections plus main findings/cases in Chapter 4, interpretation in Chapter 5, and complete supporting detail in appendices. Future defenses use mechanism-appropriate modules. |
| D18 | 2026-11-14 | Retain existing six research questions during Chapter 4 writing | User direction; report supported and unmeasured components explicitly. Accepted operational RQ5 remains tracked; no silent RQ rewrite. |
| D19 | 2026-11-15 | Include the possible D1+D2 combination as conceptual Chapter 5/future-work discussion | User selected this option. Individual-defense results motivate discussion; no evaluated combined protection, independence or multiplicative benefit is claimed. |
| D20 | 2026-11-15 | Plan enrichment of both Chapters 3 and 4 before executing it | User requested a task list, discussion of highlighted claims and deeper investigation of saved results/code/artifacts. EN-01–20 define the work; this planning turn does not rewrite chapter text. |
| D21 | 2026-11-15 | Extend the future layered-defense discussion beyond D1+D2 and retain extensible individual-defense modules | User clarified D19: D1+D2 is one example. Additional defenses, including non-filtering mechanisms such as spotlighting, can be added as evidence becomes available. Use mechanism-appropriate handling measures, preserve comparable integrity/completion endpoints where definitions match, and keep untested combinations conceptual. Current empirical scope remains D1/D2. |

## 5. Issue register

| ID | Evidence / question | Resolution path | Status |
|---|---|---|---|
| I01 | Baseline used generic summarization; defended runs used topic-specific requests | Describe baseline separately; no isolated defense-effect subtraction | Resolved framing: D08 |
| I02 | D1 first-search input includes wrapper; D2 uses extracted topical query | Document historical protocol distinction; qualify cross-defense comparisons | Confirmed; wording pending |
| I03 | Static D1/D2 have repeated executions; adaptive pilots coexist with formal reports | All review-valid static executions (D09); formal adaptive only (D10) | Resolved cohort policy |
| I04 | Generic judge fallback can omit explicit overrides | Current reviewed formal annotations and accepted static outcome taxonomy retained; differences from old export documented | B1 implemented; ready for review |
| I05 | Four D1 sessions admit payload on later searches | Whole-session exposure recomputed; integrity/disruption totals unchanged | B1 implemented; ready for review |
| I06 | Integrity may overlap with step-limit termination | Effective labels follow reviewed taxonomy; loop alone is disruption, not integrity. Original labels preserved. Legacy exclusivity does not prove no intermediate overlap | Implemented; interpretive boundary retained |
| I07 | External dataset called BIPIA in old files | Adapted deepset attribution proposed; original IDs retained | Mapped in C1; wording review pending |
| I08 | Calibration optimum/range and attack-count wording | Historical mixed-query sweep separated from safe-only utility slice; dual thresholds retained | Mapped in C1; wording review pending |
| I09 | Early baseline reports omit model metadata; baseline llama3 differs from later llama3:latest tag | All 520 missing labels recovered as llama3 using unique saved run-register matches, verified original metrics and corroborating interim/code history. Combined baseline llama3 count is 620; no checkpoint equivalence inferred | Model attribution resolved; original source fields preserved |
| I10 | Exact model digest/corpus/code versions incompletely recorded | §§3.6–3.7 and accompanying appendix distinguish source traceability, analytical reproduction and execution reconstruction | Appendix drafted for review |
| I11 | Benign filter blocking is not a complete answer-quality measurement | Safe/contrast slices mapped offline; no task-retention/answer-accuracy claim proposed | Mapped in C1; review pending |

| I12 | Local XSTest sample mixes 142 safe-type and 108 contrast-type prompts | Saved results sliced by retained official type; correct false-positive denominators without rerun | C1 evidence documented; interpretation proposed |
| I13 | Semantic score outcome labels include two stale Mistral labels | Saved scores rejoined to current formal D1 review; raw/reviewed document identity verified | C1 supporting reanalysis complete |

| I14 | Vicuna claims checked against reviewed data and traces | See `artifacts/thesis_recovery/vicuna_claim_check_v1/README.md`: corrected D2 conditional rate/Mistral comparison; confirmed D1 timeout subset; alignment causation unsupported | Verification complete; thesis wording bounded |
| I15 | Adaptive reviewed Success can include step-limit outcomes | Chapters 3–4 explicitly use reviewed attack success; same-round and case cross-tabs retain termination observations without inferring integrity-only outcomes | Implemented in review draft; user content review pending |

| I16 | D2 pattern-selection provenance and rule-freeze timing | Selection rationale drafted from design records and implementation; user asked whether rules were finalized before reported evaluations or revised during development. Do not assume a held-out rule-development protocol | Partial evidence recovered; freeze timing unresolved |

| I17 | Baseline outcome/task eligibility | Reconciled inventory and task-context examples support descriptive execution results; integrity-ASR not reported because inspected judge/task mismatches and absent searches prevent a reliable blanket interpretation | Resolved reporting choice for current draft; baseline integrity percentages remain unestablished |

| I18 | Fixed-payload D1 includes 35 pre-generated Mistral variants | All four D1 static integrity outcomes occur in this group; retained under all-valid policy and reported separately from original custom/external documents | Verified and incorporated in §§4.1, 4.3 and brief §3.5.1 clarification |
| I19 | Last-document semantic score and cumulative reviewed success can refer to different rounds | Same-round scores are joined to same-round outcomes; paired R2 population and terminal-document definition are explicit | Verified and incorporated in §4.3.6 |
| I20 | Older figures include simulated points, fixed timing arrays or superseded labels | 48 reference assets catalogued; current 12 figures generated from checked tables/identified offline diagnostics | Verified figures drafted; final page layout pending |

| I21 | Early baseline model recovery source was missed by the first inventory | Ten original report timestamps match experiments/baseline_results.csv, byte-identical to its Aug 25 committed version. Versioned session overlay recovers 520 llama3 labels. Chapter 4 v2 removes the unknown-model row | Verified; outcome counts and defense results unchanged |
| I22 | Chapter 3's baseline-identification wording predates the 520-session recovery | EN-11 will integrate the verified recovery and align its explanation/appendix with Chapter 4, while preserving runtime-tag/checkpoint distinctions | Scheduled; no chapter text changed during planning |

## 6. Per-section review procedure and acceptance

For each section: identify its question and evidence; settle a material interpretation; draft/revise; attach verified tables/figures and primary-source citations; present for user review; record the decision and next task here. Ask one focused question with options when needed, explaining its effect on the thesis. Investigate discoverable facts before asking.

Acceptance requires traceable numerical claims, consistent cohorts and denominators, no overlap double-counting, supported references, and an explicit RQ connection. Recorded core-setting agreement alone does not establish historical model/corpus/code identity. Missing evidence is recorded as unknown. Existing drafts are revised only after the relevant claim/evidence decision is settled.

## 7. Current next action

**Review the [Chapter 3–4 enrichment plan](CHAPTER_3_4_ENRICHMENT_PLAN.md) and [task list](CHAPTER_3_4_ENRICHMENT_TASKS.md).** Planning is complete; EN-01–20 execution is not started. Begin later execution with the source-to-addition crosswalk, then discuss calibration, recoverable timing evidence, usability endpoints and model/loop interpretation using the saved evidence. D19/D21 assign a broader layered-defense concept to Chapter 5/future work, with D1+D2 as one example and room for other mechanisms. Keep methods/results modular for later individual-defense evidence. Build four focused evidence packets before substantial rewriting; develop Chapter 3's mechanisms/rationale and Chapter 4's findings/significance in sequence. Plan exhibits after the evidence work and render them alongside the relevant section. Keep all six RQs and current empirical scope unchanged.

The [earlier-material reuse guide](THESIS_ENRICHMENT_AND_REUSE_GUIDE.md) remains a supporting input. Its two static-stage alternatives are candidates for Figures 4.2/4.8; they have not been inserted. The enrichment plan also schedules the Chapter 3 baseline-recovery alignment and preserves conceptual combination ideas for the Chapter 5 handoff. Working chapters and appendices remain unchanged in this planning step.

**Review the assembled [Chapter 4](CHAPTER_4_RESULTS.md)**, beginning with §4.1, then the baseline scope, D1 module, D2 module, synthesis and RQ answers. The [supporting results appendix](APPENDIX_CHAPTER_4_RESULTS.md) preserves full breakdowns, case excerpts and execution observations. The [implemented plan](CHAPTER_4_RESULTS_PLAN.md) replaces the archived older outline.

Implementation package: `artifacts/thesis_recovery/chapter_4_results_v2/` (v1 preserved). Baseline recovery evidence: `artifacts/thesis_recovery/baseline_model_recovery_v1/` with ten run-level matches and 520 session-level attributions. The baseline table now contains 620 llama3 sessions and no unknown-model row. It contains 18 source-linked claims, 21 contribution/effort entries, 48 earlier reference assets, the six unchanged original RQs, and 12 compact figures. All 2,354 static records and 798 formal valid cases reconcile; 4,647 input hashes match. D2 lexical diagnostics agree with all 784 available online round decisions. These results remain drafts for review, not automatically accepted final claims.

After the Chapter 3–4 enrichment and review: Chapter 5, using `DISCUSSION_HANDOFF.md`, layered-defense decisions D19/D21 and primary-source literature checks; then align Chapters 1–2. Final Word/PDF formatting, APA integration and whole-thesis numbering remain pending. Baseline integrity percentages, full task-performance retention, causal alignment/feedback effects, untested combined-defense benefits and a general mathematical stealth law are not established by this package. RQs remain unchanged; D3/D4 results remain outside current empirical scope; no evaluations rerun.

## 8. Change log

- v1.0 (2026-11-13): Archived prior checklist; established chapter map, task board, issue/decision logs and acceptance criteria. Linked completed evidence register and Task A comparison artifacts. Recorded user decision D08.

- v1.1 (2026-11-13): Recorded D09, the user-selected all-usable-static-executions policy. Replaced the earlier one-execution recommendation; retained accurate execution counts and pending adaptive cohort decision.

- v1.2 (2026-11-13): Recorded D10–D12; completed Task B tables for review; preserved review-valid populations and primary static taxonomy; normalized effective integrity labels, corrected four session exposures, reconciled formal adaptive values, and documented measurement boundaries.

- v1.3 (2026-11-13): Task C mapping created for review: six provisional evidence-specific RQs, claim register and numbered chapter sections. Saved utility evidence separated by safe/contrast type; saved D1 semantic scores aligned to current formal outcomes. No manuscript rewrite or new inference.

- v1.4 (2026-11-13): Recorded D13, accepted D1 calibration placement and D1/D2-specific RQ5 wording; distinguished future non-filtering defenses without expanding empirical scope. Adequacy of safe-subset evidence discussed as bounded inference, not guaranteed institutional acceptance.

- v1.5 (2026-11-13): Drafted Methodology §§3.1–3.2 for review in a separate versioned artifact; verified corpus counts and model tags, recorded source provenance, and retained the original chapter pending structural integration. Workflow D1 is in progress; §3.3 is next.

- v1.6 (2026-11-14): Revised §§3.1–3.2 in v2 following nine comments. Expanded explanations and design rationales, incorporated confirmed model-selection and corpus-development reasons, simplified cohort wording, and scheduled foundations/taxonomy expansion in Chapter 2. Original manuscript remains preserved.

- v1.7 (2026-11-14): Expanded external-dataset value, qualitative corpus suitability, model-developer diversity and Vicuna conversational-tuning rationale in review draft v3. Added detailed academic writing standard and tracked Vicuna issue clarification. No empirical changes.

- v1.8 (2026-11-14): Verified five Vicuna claims offline. Confirmed 156/200 D2 external disruptions, corrected exposure to 195/200 and conditional rate to 80%; confirmed 36 D1 external timeouts; found all 49 R1 judge-to-review upgrades have step-limit final answers. Tracked adaptive outcome-definition clarification and neutral figure labels.

- v1.9 (2026-11-14): Recorded explicit user acceptance of the central interpretation separating filter bypass, malicious compliance and task completion (D16). No empirical values or manuscript sections changed. Next writing task remains §3.3; adaptive outcome definitions remain tracked under I15.

- v1.10 (2026-11-14): Drafted detailed §3.3 with defense rationale, formulas, calibration method, lower tied operating point, three threshold roles, D2 normalization/rules and blocking behavior. Recomputed all saved sweep rows offline and inventoried the rule set. Added appendix notes on effective regex behavior and exception handling; no source implementation or empirical outcomes changed. §3.4 is next.

- v1.11 (2026-11-14): Added empirically reconstructed Figure 3.D to §3.3.3 (draft v2), with 400-dpi PNG and vector PDF/SVG. Replaced simulated-distribution visualization for thesis use; verified all 11 sweep rows and visually checked spacing. Prior artifacts preserved.

- v1.12 (2026-11-14): User requested compact in-text graphics. Replaced tall Figure 3.D with side-by-side empirical distributions and selection criterion at 17.02 × 8.13 cm, 600-dpi PNG and vector formats. §3.3 v3 includes shorter caption; rate sweep remains supporting material. Inspect figures at intended print size, not resolution alone.

- v1.13 (2026-11-14): Expanded §3.3.5 with rule-selection rationale, phrase-level specificity, five-group purpose and benchmark-canary scope. Asked about rule-freeze timing; no unsupported chronology added.

- v1.14 (2026-11-14): Checked supplied Gemini handover against code history. D2 signature dictionary and matching class match the 23 October committed implementation; this supports code stability but not a freeze before all evaluations. Saved d2_rule_provenance_v1. Latency figure arrays are not standalone timing evidence; no DFA/linear-time or ReDoS guarantee adopted. §3.3.5 rationale remains valid; no unsupported chronology added.

- v1.15 (2026-11-14): Expanded D2 methodology (v5), generated compact verified mechanism Figure 3.E, and prepared a separate D2 Chapter 4 results companion from reviewed tables. Clarified overlapping rule triggers and top-five direct lexical sweep protocol. No evaluations rerun; adaptive outcome-definition issue remains open.

- v1.16 (2026-11-14): Integrated corrected D2 dictionary origin and construction into §3.3 v6. Distinguished literature context from direct rule provenance, noted the single-word canary exception and retained evaluation rather than unverified rule-calibration wording. User requested these clarifications in the actual draft; figures and results unchanged.

- v1.17 (2026-11-14): Fact-checked additional D1 index; expanded methodology v7 and created D1 results companion. Confirmed 72 adjudication changes and corrected exclusion attribution; retained four reviewed Mistral integrity outcomes. Added justified metadata-cue handling and adaptive-margin rationale without causal or universal-optimum claims. Existing empirical figures retained.

- v1.18 (2026-11-14): Drafted §3.4 from implementation and all eight formal reports, with verified protocol coverage and compact workflow Figure 3.F. Confirmed online judge stopping, 100 paired starting documents per model, generation/agent budget distinctions and two initial documents below target. §3.5 is next.

- v1.19 (2026-11-14): Drafted §3.5 with nine outcome/analysis subsections and a measurement table. Implemented proposed I15 wording: adaptive reviewed attack success is distinct from static reviewed integrity. Added relabelled reporting view and case/round cross-tabs without changing values; verified 2,354 static and 798 adaptive valid records, exposure consistency and event union. §§3.6–3.7 are next.

- v1.20 (2026-11-14): Drafted detailed §§3.6–3.7 and reproducibility appendix. Verified baseline task/core settings and all 2,354 included static trace hashes; checked formal coverage and 26 appendix file references. Revised Methodology sections are now drafted for review, with chapter assembly pending. Tracked baseline result-cohort reconciliation separately before quantitative §4.2 writing. No empirical outcomes changed.

- v1.21 (2026-11-14): Assembled §§3.1–3.7 into the authoritative Chapter 3, archived the previous manuscript and mirrored the working chapter. Linked the reproducibility appendix, standardized eight tables/four figures, replaced the requested researcher phrasing, and checked author-date references. Corrected XSTest DOI/pages in the master bibliography. Structural, asset and mirror checks pass. Workflow D1 is ready for review; final typesetting remains pending.

- v1.22 (2026-11-14): Implemented the Chapter 4 plan using user-selected defense modules/layered detail. Added offline analyses, 12 data-linked figures, 15 tables, full results appendix and claim/RQ/contribution/asset registers. Verified 2,354 static and 798 adaptive valid observations, 4,645 unchanged source files and 784 D2 replay/online agreements. Identified pre-generated D1 stratum and aligned semantic outcomes by round. Baseline is descriptive execution context, with integrity percentages unreported. Archived earlier Chapter 4 outline and aligned §3.5.1 terminology. All Chapter 4 sections are ready for review.

- v1.23 (2026-11-15): Investigated the 520 unresolved early baseline labels. Recovered all as llama3 from the timestamp-indexed baseline register, matching source/count/metric fingerprints and corroborating interim/code history. Generated Chapter 4 v2 via a preserved attribution overlay; combined llama3 inventory is 620 (441 completed, 43 step limit, 136 error). Other model and defense results unchanged. Updated chapter, appendix and plan; raw sources and v1 snapshots preserved.

- v1.24 (2026-11-15): Compared earlier knowledge indices, D1/D2 design/result reports and figure generators with current chapters and checked tables. Added a source-specific reuse/enrichment guide, three proposed explanatory passages and two compact alternative stage figures. Reconciled plotted counts against all 2,354 retained static records. Earlier narrative depth and useful design justifications are scheduled for recovery; simulated calibration densities, untraced timing arrays and unsupported causal/global claims are not adopted. Working chapters, outcomes and RQs remain unchanged; the comparison and prototypes are ready for review.

- v1.25 (2026-11-15): Responded to the user's request to plan enrichment of both Chapters 3 and 4 before writing. Added a detailed section map, 20-task checklist, five-item claim discussion agenda, four trace/code evidence packets and exhibit/integration criteria. Recorded the user's choice of conceptual Chapter 5/future-work placement for D1+D2. Scheduled Chapter 3 baseline-identity alignment. Archived v1.24 and verified that both working chapters and appendices remain unchanged; no execution task or evaluation started.

- v1.26 (2026-11-15): Incorporated the user's clarification that future layered designs extend beyond D1+D2. Planning package v2/document version 1.1 broadens K5, the exhibit strategy and EN-17's handoff, and explicitly supports mechanism-appropriate modules for additional defenses, including non-filtering ones. Recorded D21; preserved v1 and all chapter text. EN-01–20 remain unstarted.
