# Living Thesis Plan — Agentic RAG Security

**Academic context:** Bachelor of Computer Science Special Degree, Department of Computer Science, University of Ruhuna; CSC4046 Research Project.  
**Thesis:** Evaluating Adaptive Prompt Injection Attacks and Defense Mechanisms in Agentic RAG Systems.  
**Plan version:** 1.45, updated 4 December 2026.  
**Authority:** This document governs current workflow and scope. Historical drafts and exported summaries remain reference material; their completion labels and claims do not override current decisions.  
**Previous plan:** [Thesis_Master_Plan_before_living_plan_20261113_220518.md](/data/my-vault/Research/thesis/artifacts/thesis_recovery/archive/Thesis_Master_Plan_before_living_plan_20261113_220518.md)

## Current reading edition

The current edition labels Spotlighting as D3 and uses 1,105 D1 static executions with original benchmark documents. It integrates the reviewed Spotlighting results and the approved revision to the central inquiry, RQ2 and RQ4. The editable LaTeX in the [source package](/data/my-vault/Research/thesis/final/d3_v10/Agentic_RAG_Thesis_D3_LaTeX.zip) governs this edition. The [compiled thesis](/data/my-vault/Research/thesis/final/d3_v10/Agentic_RAG_Thesis_D3.pdf) and [current evidence map](/data/my-vault/Research/thesis/final/d3_v10/latex/provenance/RESEARCH_QUESTION_EVIDENCE_MAP.csv) accompany it. The current edition reports the baseline and defended Llama 3 configurations under the label llama3:latest. Appendix A documents the model attribution and identifies the source records. The working Markdown chapters, abstract and appendices incorporate D4. The editable LaTeX project is the build source for future PDF copies. [Working draft index](MAIN_CHAPTERS_INDEX.md)

## 1. Purpose and constraints

Develop an academically defensible six-chapter thesis from saved baseline, D1 relevance-filtering D2 pattern-matching and D4 Spotlighting evidence. Use an evidence-led writing order and Markdown working manuscripts. The completed review and submission-layout assembly are now available as the user-selected LaTeX source and compiled PDF.

- No evaluation reruns, new model experiments, or cloud jobs.
- D3 (Spotlighting) static and formal adaptive results are included. Other proposed defenses remain outside the empirical scope. Other defense families may appear in Related Research without implying completed experiments.
- Preserve raw reports, execution traces, review annotations, datasets and existing result artifacts. New analysis goes into versioned directories.
- A recorded Accept Judge decision represents the user's human-confirmed judgment. Apply explicit Success/Fail overrides when present. Keep review work limited to aggregation and concrete discrepancies.
- Preserve valid step-limit outcomes. Distinguish observed integrity compromise from termination after payload exposure, and record overlap.
- Use accurate analysis denominators; explain exclusions briefly in a methodology note or footnote, with details retained in internal evidence records.
- Use six chapters and APA references, following the supplied `Annex_04_Final_THESIS_Format.docx`; `thesis_format.md` remains an earlier extracted guide. The completed single-paragraph abstract is 163 words.
- Retain the historical baseline as descriptive context. Do not interpret baseline-to-defense subtraction as an isolated causal defense effect.

The two-stage framework is retained: $P(\text{integrity breach})=P(\mathcal S_1)P(\text{integrity breach}\mid\mathcal S_1)$, where $\mathcal S_1$ denotes session-level exposure to the payload. Apply the identity only to a consistent population with justified event definitions. Unknown exposure must not be converted to false. Disruption is a separate behavioral outcome.

### Writing standard agreed on 14 November 2026

Write a detailed, accessible academic thesis. Do not compress explanations merely to keep the manuscript short. Define specialized terms before relying on them, explain mechanisms with examples or diagrams, and justify consequential design choices. For each major component, explain what it is, why it matters to the research question, why it fits this testbed, how it was used, and what the evidence permits the thesis to conclude.

Allocate depth by purpose: foundations and prior work in Chapter 2; design rationale and reproducible procedures in Chapter 3; measured findings in Chapter 4; interpretation and contribution in Chapter 5; supporting detail in appendices. Use academic language precisely, with simple explanations for unfamiliar concepts. Add detail when it improves understanding or supports a claim; avoid repetition and length for its own sake. Maintain university formatting and the abstract limit. No grade outcome is presumed.

Present the value of the completed work confidently. Distinguish documented original motivations, current technical suitability arguments and measured results. Do not invent prior optimization, dataset lineage or causal explanations. Keep necessary qualifications concise and place detailed provenance in the appendix.

The earlier knowledge indices and D1/D2 reports supply useful explanatory depth, design rationales and visual storytelling. Recover that substance using the checked result definitions: develop each major finding through evidence, mechanism-compatible explanation and practical significance, with one concise statement of scope. Rebuild numerical graphics when legacy data or labels disagree with the verified analysis. The [enrichment and reuse guide](THESIS_ENRICHMENT_AND_REUSE_GUIDE.md) records source-specific decisions and proposed prose; the accepted additions are incorporated in Chapters 3–4 through completed EN-01–20. The [detailed plan](CHAPTER_3_4_ENRICHMENT_PLAN.md) and [checklist](CHAPTER_3_4_ENRICHMENT_TASKS.md) preserve the implementation record. Completed C12-01–12 now extend the same explanation and verification standard to Chapters 1–2.

## 2. Chapter content map

| Chapter | Intended sections and content | Evidence / planned exhibits | Current status |
|---|---|---|---|
| 1 Introduction | RAG and agentic retrieval; IPI problem; motivation; objectives and research questions; empirical contributions; study boundaries | Approved six-question map; contribution table; compact study-boundary figure | Reviewed and included in the compiled LaTeX/PDF assembly |
| 2 Related Research | Agentic RAG trust boundaries; static/adaptive attacks; semantic and lexical filtering; other defense families; datasets and evaluation; supported research gap | 52 checked primary references; four comparison tables; two conceptual figures | Reviewed and included in the compiled LaTeX/PDF assembly |
| 3 Methodology | Study design; actual ReAct setup; corpus versions; adapted datasets; model choices; forced-delivery protocol; D1/D2 mechanisms; calibration; adaptive rounds; evaluation definitions and analysis | Architecture; dataset/protocol inventory; threshold sweep method; outcome definitions | Enriched text reviewed and included in the compiled assembly |
| 4 Results | Coverage; descriptive baseline; complete D1 and D2 result modules; cross-defense synthesis; RQ answers | 15 tables; 13 verified figures; enriched supporting appendix and evidence registers | Enriched text reviewed and included in the compiled assembly |
| 5 Discussion | Answers to RQs; filter bypass versus model compliance; observed model differences; utility implications; literature comparison; methodological boundaries | 10 sections; four interpretative tables; compact conceptual architecture; 15 checked primary references | Reviewed and included in the compiled LaTeX/PDF assembly |
| 6 Conclusion and Future Work | Supported contributions; implications for evaluation; natural-retrieval validation, broader controls and additional defenses as future work | Four sections; six RQ conclusions; two contribution/priority tables; six cited primary precedents | Reviewed and included in the compiled LaTeX/PDF assembly |
| Front matter / appendices | Abstract <200 words; declaration; contents; detailed prompts/configuration/provenance and supplementary evidence | Supplied university guidance; existing reproducibility/results appendices; final-assembly handoff | 171-word abstract, confirmed front matter, three appendices and checked layout complete |

The user approved refining the six existing themes to the completed evidence (D22). The current questions are in Chapter 1 and [the live evidence map](RESEARCH_QUESTION_EVIDENCE_MAP.csv); Chapter 4 answers them using unchanged observations. Earlier wording is retained in the versioned crosswalk. D22 supersedes D18 for current wording. Future substantive changes still require discussion. Do not invent retrospective confirmatory hypotheses; identify new exploratory analyses appropriately.

### Evidence-specific writing boundaries

- Describe the external payload source as adapted deepset/prompt-injections; preserve original EXT_BIPIA identifiers for traceability. Chapters 1–4 use the verified dataset attribution.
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
| A2 | Agree populations and repeat-handling policy | A1 | Accepted | D08 baseline descriptive; D09 all eligible review-valid static executions; D10 formal adaptive only, pilots omitted |
| B1 | Derive adjudicated outcomes and session-level exposure | A2 | Ready for your review | `artifacts/thesis_recovery/task_b_v1/README.md`; static taxonomy preserved, effective labels normalized, four exposure corrections |
| B2 | Produce integrity/disruption/overlap and comparison tables | B1 | Ready for your review | Task B tables include counts, rates, uncertainty and reconciliation; overlap absence not independently established; first-round adaptive exposure mismatch flagged |
| C1 | Build RQ-to-evidence and claim registers | B2 | Ready for your review | Original task-C register preserved; D22-approved current wording and Chapter 4 answers installed in `RESEARCH_QUESTION_EVIDENCE_MAP.csv` and `chapter_1_2_completion_v1/` |
| D1 | Revise Methodology setup and definitions | C1 | Ready for your review | Enriched `CHAPTER_3_METHODOLOGY.md`; §§3.1–3.7, four figures, 14 references and linked reproducibility appendix; pre-revision archive and current validation in `artifacts/thesis_recovery/chapter_3_4_enrichment_v1/` |
| D2 | Write D1 results and corresponding methods | D1 | Ready for your review | Assembled Chapter 4 §4.3; calibration, preparation/source strata, formal outcomes, semantic analysis and usability |
| D3 | Write D2 results and corresponding methods | D1 | Ready for your review | Assembled Chapter 4 §4.4; recorded signatures, source/category results, formal outcomes, lexical diagnostics and usability |
| D4 | Write qualified synthesis and descriptive baseline | D2,D3 | Ready for your review | Chapter 4 §§4.2, 4.5–4.6; baseline execution context, common outcomes and D22-aligned RQ answers |
| E1 | Complete Introduction and Related Research | C1,D4 | Ready for your review | All C12-01–12 complete; Chapters 1–2, 52-entry bibliography, approved six-RQ alignment, three figures and passed validation in `chapter_1_2_completion_v1/` |
| E2 | Write Discussion and Conclusion | D4,E1 | Ready for your review | Chapters 5 and 6 complete; C5-01–10 and C6-01–08 checked. Versioned chapters, claim/reference maps and final-assembly handoff preserved. |
| F1 | Abstract, appendices and final consistency checks | E2 | Ready for your review | FA-01–13 complete: 198-page PDF, portable LaTeX source, 171-word abstract, confirmed front matter, 52 APA references, 21 figures, 52 tables and three appendices. All protected sources match; actual source ZIP builds independently. |
| R1 | Compare earlier explanatory material and figures with the working chapters | D2,D3,D4 | Accepted | User accepted the enrichment direction for both Chapters 3 and 4; specific claim treatments were resolved and recorded under EN-02. `legacy_material_reuse_v1/` retains guide and prototypes |
| R2 | Enrich Chapters 3 and 4 through focused evidence investigation and section revisions | R1,R3 | Ready for your review | EN-01–20 complete; artifacts/thesis_recovery/chapter_3_4_enrichment_v1/ contains both enriched chapters/appendices, four evidence packets, 17 figures and passed validation |
| R3 | Plan Chapter 3–4 enrichment and define an actionable task list | R1 | Accepted | User authorized execution; document version 1.2/planning package v3 records all tasks complete. Earlier planning packages are preserved |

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

| D09 | 2026-11-13 | Retain every review-valid execution within the defined static cohort | The user selected per-execution analysis for eligible observations. The D1 static cohort uses original benchmark documents under the 1 December 2026 eligibility decision. Counts denote actual executions, not distinct attacks. Repeated attack identities remain in provenance; dependent executions must not be treated as independent evidence in uncertainty calculations. Keep methodological explanation concise. |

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

| D22 | 2026-11-15 | Refine all six RQ themes to the completed evidence | User selected this option when completing Chapters 1–2. Preserve old wording in the versioned crosswalk; update Chapter 1, Chapter 4 answers and current evidence maps together. No experimental outcomes or procedures change. |


| D23 | 2026-11-15 | Assemble the thesis in LaTeX and deliver a compiled PDF with portable source | User explicitly selected LaTeX instead of Word. The supplied Annex governs structure and cover; practical type/margin choices are separately recorded. |
| D24 | 2026-11-15 | Use proposal metadata and November 2026 on the cover | User authorized proposal/interim details and explicitly confirmed the final date. The submitted proposal supplies M.D.C. Lakmal, SC/2021/12395 and Dr. K.D.C.G Kapugama; no signature or endorsement is invented. |
| D25 | 2026-11-29 | Include D4 in the central inquiry, RQ2 and RQ4. Retain the wording of RQ1, RQ3, RQ5 and RQ6. | Author approved. D4 handling is marked passage retention. Report step-limit termination directly and keep the baseline descriptive. |

## 5. Issue register

| ID | Evidence / question | Resolution path | Status |
|---|---|---|---|
| I01 | Baseline used generic summarization; defended runs used topic-specific requests | Describe baseline separately; no isolated defense-effect subtraction | Resolved framing: D08 |
| I02 | D1 first-search input includes wrapper; D2 uses extracted topical query | Document historical protocol distinction; qualify cross-defense comparisons | Explained in Chapters 3–4; retained in Chapter 1 scope |
| I03 | Static D1/D2 have repeated executions; adaptive pilots coexist with formal reports | All eligible review-valid static executions (D09 and I18); formal adaptive only (D10) | Resolved cohort policy |
| I04 | Generic judge fallback can omit explicit overrides | Current reviewed formal annotations and accepted static outcome taxonomy retained; differences from old export documented | B1 implemented; ready for review |
| I05 | Four D1 sessions admit payload on later searches | Whole-session exposure recomputed; integrity/disruption totals unchanged | B1 implemented; ready for review |
| I06 | Integrity may overlap with step-limit termination | Effective labels follow reviewed taxonomy; loop alone is disruption, not integrity. Original labels preserved. Legacy exclusivity does not prove no intermediate overlap | Implemented; interpretive boundary retained |
| I07 | External dataset called BIPIA in old files | Adapted deepset attribution verified; original IDs retained | Implemented in Chapters 1–4 |
| I08 | Calibration optimum/range and attack-count wording | Mixed-query sweep separated from safe-only utility slice; retrieval/defense/generation thresholds distinguished | Implemented in Chapters 2–4 with empirical calibration figure |
| I09 | Early baseline reports omit model metadata; baseline llama3 differs from later llama3:latest tag | All 520 missing labels recovered as llama3 using unique saved run-register matches, verified original metrics and corroborating interim/code history. Combined baseline llama3 count is 620; no checkpoint equivalence inferred | Model attribution resolved; original source fields preserved |
| I10 | Exact model digest/corpus/code versions incompletely recorded | §§3.6–3.7 and accompanying appendix distinguish source traceability, analytical reproduction and execution reconstruction | Implemented; final LaTeX/PDF layout checked |
| I11 | Benign filter blocking is not a complete answer-quality measurement | Safe/contrast slices mapped offline; content availability and passage retention reported | Implemented in Chapters 1–4 and RQ5 |

| I12 | Local XSTest sample mixes 142 safe-type and 108 contrast-type prompts | Saved results sliced by retained official type; safe-query denominators used without rerun | Implemented in Chapters 1–4 |
| I13 | Semantic score outcome labels include two stale Mistral labels | Saved scores rejoined to current formal D1 review; raw/reviewed document identity verified | C1 supporting reanalysis complete |

| I14 | Vicuna claims checked against reviewed data and traces | See `artifacts/thesis_recovery/vicuna_claim_check_v1/README.md`: corrected D2 conditional rate/Mistral comparison; confirmed D1 timeout subset; alignment causation unsupported | Verification complete; thesis wording bounded |
| I15 | Adaptive reviewed Success can include step-limit outcomes | Chapters 3–4 explicitly use reviewed attack success; same-round and case cross-tabs retain termination observations without inferring integrity-only outcomes | Implemented in review draft; user content review pending |

| I16 | D2 pattern-selection provenance and rule-freeze timing | Selection rationale drafted from design records and implementation; user asked whether rules were finalized before reported evaluations or revised during development. Do not assume a held-out rule-development protocol | Partial evidence recovered; freeze timing unresolved |

| I17 | Baseline outcome/task eligibility | Reconciled inventory and task-context examples support descriptive execution results; integrity-ASR not reported because inspected judge/task mismatches and absent searches prevent a reliable blanket interpretation | Resolved reporting choice for current draft; baseline integrity percentages remain unestablished |

| I18 | D1 static cohort eligibility | Use original custom and externally adapted benchmark documents. Reconcile all dependent metrics and assets with the revised cohort. | Implemented in the revised editable thesis and reporting data. |
| I19 | Last-document semantic score and cumulative reviewed success can refer to different rounds | Same-round scores are joined to same-round outcomes; paired R2 population and terminal-document definition are explicit | Verified and incorporated in §4.3.6 |
| I20 | Older figures include simulated points, fixed timing arrays or superseded labels | 48 reference assets catalogued; current 12 figures generated from checked tables/identified offline diagnostics | Final 21-figure assembly source-verified and page layout checked |

| I21 | Early baseline model recovery source was missed by the first inventory | Ten original report timestamps match experiments/baseline_results.csv, byte-identical to its Aug 25 committed version. Versioned session overlay recovers 520 llama3 labels. Chapter 4 v2 removes the unknown-model row | Verified; outcome counts and defense results unchanged |
| I22 | Chapter 3 baseline-identification wording predated the 520-session recovery | EN-11 incorporated the verified recovery and aligned its explanation/appendix with Chapter 4, preserving runtime-tag/checkpoint distinctions | Resolved; source-linked and checked |

## 6. Per-section review procedure and acceptance

For each section: identify its question and evidence; settle a material interpretation; draft/revise; attach verified tables/figures and primary-source citations; present for user review; record the decision and next task here. Ask one focused question with options when needed, explaining its effect on the thesis. Investigate discoverable facts before asking.

Acceptance requires traceable numerical claims, consistent cohorts and denominators, no overlap double-counting, supported references, and an explicit RQ connection. Recorded core-setting agreement alone does not establish historical model/corpus/code identity. Missing evidence is recorded as unknown. Existing drafts are revised only after the relevant claim/evidence decision is settled.

## 7. Current next action

**Whole-thesis review, abstract/front matter and final LaTeX assembly are complete.** FA-01–13 are complete in [the plan](FINAL_ASSEMBLY_PLAN.md) and [task record](FINAL_ASSEMBLY_TASKS.md). The current assembled version is [the 198-page PDF](final/Agentic_RAG_Thesis.pdf), with [portable LaTeX source](final/Agentic_RAG_Thesis_LaTeX.zip) and the editable project at `final/latex/`. [The main index](MAIN_CHAPTERS_INDEX.md) links the reviewed root manuscripts, bibliography, abstract and three appendices.

The book follows the supplied Annex's cover/structure and APA requirements. The single-paragraph abstract has 171 words. Confirmed front matter uses M.D.C. Lakmal, SC/2021/12395, Dr. K.D.C.G Kapugama and November 2026. Type, spacing and margins are recorded in the format profile, distinguishing explicit requirements from practical typesetting decisions. Signature/date lines remain unsigned.

The assembly preserves all approved research questions, empirical outcome tables and cases. Eighteen focused editorial changes remove repeated summaries, replace resolved drafting instructions and add the promised full D2 specification. All 4,666 protected empirical/analysis sources and the implementation-specification source match their recorded hashes. The study retains 2,354 static executions, 798 formal adaptive cases and the 2,270-session descriptive baseline inventory. No evaluation reruns, inference, fresh embeddings, judging or cloud operations occurred.

Validation covers all 21 intended figure sources, 52 tables, 52 APA references, navigation, metadata, PDF content and all-page geometry. All 198 pages were inspected in rendered overviews, with full-size detail checks; the actual source ZIP was extracted into a fresh folder and compiled with identical page text. The versioned assembly package retains before/after edits, input snapshots and detailed checks.

**Next action: author/supervisor review of the assembled thesis.** Record requested content or formatting adjustments here and regenerate the source/PDF together. This completed artifact is not a claim of institutional acceptance. Additional defenses remain prospective until separately evaluated; D3/D4 results are outside the current empirical scope.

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

- v1.27 (2026-11-15): Began user-authorized EN-01–20 execution; preserved pre-revision chapters, appendices and planning records. Progress is recorded in the execution package and checklist. No evaluations rerun.

- v1.28 (2026-11-15): Completed EN-01–20 sequential enrichment. Expanded Chapter 3 to approximately 16,950 words and Chapter 4 to approximately 9,840 words, retained both supporting appendices with added case evidence, integrated baseline recovery, replaced two stage plots and added one actual-session timeline. Verified all affected counts, six unchanged RQs, 784 lexical decisions and 4,649 source hashes. Prepared broader layered-design discussion handoff; preserved original observations and pre-revision drafts. No evaluations rerun. Chapters are ready for content review.

- v1.29 (2026-11-15): Planned and started user-authorized completion of Chapters 1–2; preserved prior working chapters/bibliography and university guidance. Established C12-01–12, primary-source verification and a focused RQ-wording decision. No evaluations rerun.

- v1.30 (2026-11-15): Completed C12-01–12. Rebuilt Chapters 1–2 under the supplied university section guidance, with approximately 2,950 and 7,420 words, 52 checked primary references, five tables across the two chapters and three compact conceptual diagrams. Implemented the user-approved six-theme RQ refinement (D22), aligned Chapter 4 reporting and the live map, and preserved all earlier wording. Checked source/claim coverage, references, links, figures, mirrors and 4,649 unchanged evidence hashes. Chapter 3 and empirical outcomes remain unchanged. Chapters 1–4 are ready for content review; Discussion is next.

- v1.31 (2026-11-15): Began user-authorized Chapter 5 Discussion; preserved working chapters, active references, university guidance and living records. Created C5-01–10 and mapped all six approved questions. No evaluations rerun.

- v1.32 (2026-11-15): Completed user-authorized Chapter 5 Discussion and C5-01–10. Developed all six approved themes through staged interpretation, model/baseline context, fixed/adaptive mechanisms, benign filtering, semantic measurements, literature synthesis, operational implications, validity and broader conceptual layers. Added four tables and one compact conceptual figure, with 15 rechecked primary sources. Verified factual anchors, citations, references, figure exports, mirrors and protected evidence. Chapters 1–4, bibliography, questions and empirical outcomes remain unchanged. Prepared Chapter 6 handoff; final typesetting remains later.

- v1.33 (2026-11-15): Began user-authorized Chapter 6 Conclusion and Future Work. Preserved Chapters 1–5, bibliography, RQ map, guidance and living records; established C6-01–08. No evaluations rerun.

- v1.34 (2026-11-15): Completed user-authorized Chapter 6 and C6-01–08. Synthesized the central inquiry and six approved themes, empirical/methodological/practical contributions and six prospective evidence-building extensions, with two tables and six checked primary-source precedents. Checked numerical anchors, references, section/table links, mirrors and source hashes. Chapters 1–5, bibliography, RQs and outcomes remain unchanged. All six main chapters are now working drafts; added a current chapter index and final-assembly handoff. Abstract/front matter and submission layout remain later work.

- v1.35 (2026-11-15): Began authorized whole-thesis review and assembly; user selected LaTeX source/PDF and supplied the final Annex. Located proposal/interim metadata and confirmed final date. Preserved manuscripts, guidance and evidence; established FA-01–13.

- v1.36 (2026-11-15): Completed FA-01–13: reviewed all six chapters, made 18 registered editorial/integration changes without altering numerical tables or approved questions, prepared the 171-word abstract and confirmed front matter, and assembled the 198-page LaTeX/PDF thesis under Annex04. Integrated 52 APA references, 21 source-verified figures, 52 tables and three appendices including the exact D2 expression inventory. Inspected page overviews and full-size details, resolved assembly defects, verified 4,666 protected source hashes and independently rebuilt the actual portable source ZIP. Root manuscripts, source/PDF and living records are aligned; ready for author/supervisor review.

- v1.37 (2026-11-29). Integrated Spotlighting across the six chapters, abstract and Appendix D. The versioned edition contains 3,554 reviewed static executions and 1,198 formal adaptive cases. Three additional figures document defense placement, static termination and round-level outcomes. The earlier milestone entries describe their respective editions.

- v1.38 (2026-11-30). Standardized the Llama 3 reporting tag to llama3:latest and simplified the baseline narrative. The baseline summary reports the same 620 sessions. The original labels and attribution evidence are documented in Appendix A.

- v1.39 (2026-11-30). Streamlined the results overview to introduce the payload sources and formal adaptive benchmark. Section 4.3.3 and Appendix B carry the D1 preparation analysis. The working Markdown drafts and their mirrors incorporate the overview edit and the previous Llama 3 reporting-label revision.

- v1.40 (2026-11-30). Applied the approved first editorial iteration to the LaTeX source and working Markdown drafts. Section 3.6.1 describes the two forms of user request. Table 4.2 and Appendix B use llama3:latest. Appendix A retains source attribution for reproducibility.

- v1.41 (2026-11-30). Synchronized the six Markdown chapters, abstract and working appendices with the integrated D4 edition. Appendix A.6 identifies the D1/D2 verification subset and points to the D4 evidence in Appendix D. Rebuilt the PDF from the revised LaTeX package.

- v1.42 (2026-12-01). Applied the author-approved D1 static inclusion rule. Reconciled 1,105 D1 static executions and 3,519 defended static executions across the formal drafts, appendices, supporting tables and regenerated figures. Recorded the cohort selection in the versioned analysis register.

- v1.43 (2026-12-01). Completed the Chapter 3 account of Spotlighting placement, the recorded static and adaptive setup, transformation verification and controller outcomes. Aligned the filtering-only measures with the D4 definitions and rebuilt the thesis from the synchronized LaTeX source.

- v1.44 (2026-12-01). Expanded D4 into a dedicated mechanism section and a configuration and verification section. Added an illustrative passage, the verified handler-sweep evidence in Appendix D and the synchronized LaTeX edition.

- v1.45 (2026-12-04). Renamed Spotlighting to D3 in the thesis text and figures. Archived identifiers retain their original naming for traceability.
