# Chapter 3–4 Enrichment Plan

**Version:** 1.2. **Date:** 15 November 2026. **Status:** EN-01–20 implemented and verified; enriched chapters ready for content review. Earlier planning versions remain preserved. Task IDs are unchanged.

**Working manuscripts:** [Chapter 3](/data/my-vault/Research/thesis/CHAPTER_3_METHODOLOGY.md) and [Chapter 4](/data/my-vault/Research/thesis/CHAPTER_4_RESULTS.md).

**Execution checklist:** [Chapter 3–4 enrichment tasks](/data/my-vault/Research/thesis/CHAPTER_3_4_ENRICHMENT_TASKS.md). The [living master plan](/data/my-vault/Research/thesis/Thesis_Master_Plan.md) governs overall scope. This plan expands its enrichment task into bounded work packages. Earlier document instructions and “mandatory” claims remain reference material and do not override the user's decisions.

## 1. Intended outcome

Develop fuller, clearer Chapters 3 and 4 that explain the research effort and the knowledge obtained from it. Chapter 3 should make the apparatus, experimental choices and analysis understandable and reproducible. Chapter 4 should explain what the measurements reveal, how the individual observations support each finding, and why those findings are useful for evaluating agentic RAG security.

The revision should recover the strongest features of the earlier D1/D2 reports: detailed design rationales, simple mechanism explanations, worked examples, interpretation of variation and informative graphics. Every numerical claim must retain its checked definition and source population. Length follows explanatory substance, rather than a target word count.

The authorized execution completed the focused evidence investigation and topic-by-topic chapter revisions. Pre-revision working files are preserved. The execution record, source manifests and validation are in [chapter_3_4_enrichment_v1](/data/my-vault/Research/thesis/artifacts/thesis_recovery/chapter_3_4_enrichment_v1/README.md).

## 2. Agreed scope and writing rules

- Use saved data, code, logs, reviews and version history. No evaluation reruns, new inference, new model judgments or cloud operations. Derive additional tables, counts and figures offline when justified; do not run a script merely because its filename suggests analysis if it also calls an embedding or generative model.
- Current empirical results remain D1 and D2, with the undefended baseline as descriptive context. The chapter structure must accommodate additional defenses as their evidence becomes available, including filtering mechanisms and mechanisms that transform, tag or structure retrieved content, such as spotlighting. Add mechanism-appropriate methods/results modules and then update the shared synthesis; do not force every defense into a filter pass/block definition. Do not introduce D3/D4 results in the current revision.
- Retain all review-valid static executions and formal adaptive populations already agreed. Do not select cases or cohorts to obtain a favorable outcome. Use representative cases to explain findings, with selection rules and full identifiers in the supporting record.
- Preserve human-confirmed judgments and existing exclusions. Do not reopen a general human-review audit. Investigate only a concrete inconsistency that affects a claim or example.
- Maintain separate definitions for static integrity, observed disruption, static session exposure, adaptive recorded bypass and adaptive reviewed success. Static and adaptive endpoints must not become interchangeable because they share a percentage scale.
- Retain all six existing research questions during this revision. Flag coverage gaps for discussion instead of silently changing the questions.
- Explain a finding positively before giving its concise scope statement. Keep material qualifications visible where they affect interpretation; retain detailed verification records in the appendices.
- Chapter 3 explains what was done and why; Chapter 4 develops measured findings and their immediate interpretation; Chapter 5 later connects them to the broader literature and deployment implications. Avoid duplicating a full explanation in all three places.
- Record original motivations separately from technical suitability arguments developed during writing. User-confirmed motivations include local model availability, manageable computing cost, family variety and corpus augmentation to improve query coverage.
- **Decision clarified on 15 November:** include a conceptual discussion of layered defense designs in Chapter 5 or future work that can incorporate additional defense mechanisms. D1+D2 is one example, not the limit of the discussion. Consider the roles, ordering and potential interactions of filtering, tagging, transformation or instruction-boundary mechanisms as appropriate to the verified literature and future research. No efficacy, independence or multiplicative-benefit claim is added without evaluation evidence.

## 3. Evidence-first investigation

Start from the existing checked analysis, then trace the specific finding into its original evidence. Do not repeat the entire completed inventory or human-review process.

| Evidence family | Starting points | Purpose during this revision |
|---|---|---|
| Earlier explanation and rationale | Thesis knowledge indices, D1/D2 analysis references, design/evaluation reports, enrichment guide | Find valuable arguments, examples and diagrams; classify each as measured evidence, documented design choice or proposed interpretation. |
| Checked numerical results | `artifacts/thesis_recovery/chapter_4_results_v2/data/`; Task B/C records; D1/D2 detail packages | Recover exact populations, counts and endpoint definitions before expanding prose. |
| Original execution and review evidence | Linked evaluation reports, formal adaptive reports, human annotations and agent traces | Verify the mechanism illustrated by a case, including its query, document, searches, screening decisions, response and termination. |
| Implementation | `src/rag/rag_agent.py`, `tools.py`, `defense_hooks.py`; external loader; adaptive generation/feedback procedures; configuration | Explain the actual sequence and decision rules. Compare relevant committed code and run snapshots where implementation timing matters. |
| Reproducibility and baseline recovery | Evidence register; Chapter 3 appendix; `baseline_model_recovery_v1/`; `experiments/baseline_results.csv` | Bring Chapter 3 up to date with the recovered model identities already used in Chapter 4. |
| Scientific background | Existing references and original papers/model cards/documentation | Verify technical explanations and attribution during execution. Do not adopt a literature-wide novelty claim from an old index without a supporting review. |

For each proposed addition, the evidence crosswalk must state: target subsection, reader's question, source identifiers, measured or design status, exact claim, explanatory value, necessary figure/table, and one concise interpretation boundary if needed. A detail that adds no understanding, reproducibility or evidential support should not expand the main chapter merely to increase its length.

## 4. Discussion agenda for the five highlighted issues

These items are a focused part of EN-02. Investigate discoverable facts before asking the user about interpretation or presentation. Show the relevant evidence and recommended wording when a decision is needed.

### K1. Calibration distributions and operating-point explanation

**Established starting point:** the legacy density plot constructs simulated normal samples. The saved empirical calibration and corrected compact figure already exist. The observed selection criterion ties at 0.25 and 0.30; the implementation chooses the first maximum.

**Work:** identify the exact clean-score and cross-query attack-score files, reconcile their units and threshold sweep, and inspect the current empirical plot at final width. Recover any useful annotations from the old layout. Explain why clean-content availability and attack-document similarity are both examined, why the lower tied threshold is less restrictive, and how the separate safe-query slice contributes to usability.

**Proposed treatment:** use measured distributions or empirical cumulative summaries and the actual sweep. Keep the current valid empirical graphic if it already communicates these points. Discuss the form of the graphic and explanation; do not treat simulated samples as measured observations.

**Completion:** source-linked plot decision and a short calibration claim ready for §§3.3.3 and 4.3.1.

### K2. Latency and operational-cost claims

**Established starting point:** the old latency figure contains fixed arrays without linked timing records. Agent-session duration and isolated chunk-filter execution time are different measurements.

**Work:** search preserved benchmark outputs, notebook/data files, relevant logs and version history for genuine timing observations and their measurement procedure. This is a bounded source-recovery search, not a new benchmark. Record candidate evidence and what it actually measures.

**Proposed treatment:** recover a quantitative timing result only if its inputs, timing boundary, units and environment can be traced. Otherwise retain a justified architectural statement: D2 applies a local explicit rule set and does not add a generative-model judgment. Do not substitute total agent durations for an unrecorded filter-only speedup.

**Completion:** one recorded decision—traceable timing evidence with its proper scope, or qualitative cost rationale with no numerical speedup figure. Lack of a recoverable microbenchmark does not block the chapter revision.

### K3. Favorable filtering/usability results

**Established starting point:** D1's saved safe-query analysis covers 142 prompts; D2's benign analysis covers 342 queries and 1,710 retrieved-passage encounters. The 108 XSTest contrasts remain separate.

**Work:** verify score-selection and screening procedures; explain the query-level and passage-level units; recover a concrete benign example where available. Connect the result to the risk of removing legitimate information. Identify which claims concern available content, passage removal or complete query blocking.

**Proposed treatment:** present favorable observed retention directly and explain its practical value. Keep answer correctness, model refusal and full task-performance retention distinct unless the saved evidence actually measures them.

**Completion:** agreed endpoint language, checked denominators and a clear bridge between Methodology and Results. No “perfect utility” guarantee is required to make this a positive contribution.

### K4. Model characteristics, loops and execution behavior

**Established starting point:** published model-family characteristics can justify a diverse selection. Saved traces provide observations about tool syntax, repeated searches, step limits and timeouts. Model age or conversational tuning was not experimentally varied in isolation.

**Work:** trace representative parsing/formatting and loop cases through controller code and run evidence. Distinguish escaped tool names, identical repeated searches, different repeated queries, terminal step limits and infrastructure timeouts. Include a relevant comparison or non-exposed termination where it helps interpretation. Verify external descriptions against original model documentation during execution.

**Proposed treatment:** explain why structured tool execution places requirements beyond fluent conversation. Describe observed differences between the evaluated configurations and their engineering implications. Present any training/architecture explanation as a mechanism hypothesis supported by literature, not an experimentally established cause.

**Completion:** an evidence-backed account for §§3.2.1–3.2.3, §§3.5–3.7 and the relevant Chapter 4 subsections, with broader interpretation reserved for Chapter 5.

### K5. Layered defenses and future mechanisms

**User decision:** include a conceptual future-work discussion that extends beyond D1 and D2 to additional defenses.

**Work:** record which property each defense inspects or which handling/control mechanism it introduces, and what the available results motivate. Keep methods/results extensible for future individual-defense evidence. Develop a broader layered-design handoff for Chapter 5/future work, with D1+D2 as one example and room for other mechanisms such as spotlighting. Consider ordering, retained context, controller behavior, cost/usability and possible interactions as research questions rather than assumed benefits. If a topology diagram is later used, mark it conceptual and exclude synthetic points that appear to be measured outcomes.

**Completion:** a concise discussion note explaining the extensible layered-design idea and what future individual/combined evaluations would need to measure. Common integrity/completion endpoints should remain comparable where their definitions match; mechanism-specific handling measures may differ. No combined protection percentages, assumed independence or new experiment is added.

## 5. Four priority findings: required evidence packets

Each packet should contain a checked summary, source identifiers, a mechanism explanation, one representative example and a contrasting example where available. Select examples by an explicit rule within the observed behavior group, not by vividness or desired conclusion. Prefer short excerpts in the main text and complete records in the appendix.

| Packet | Investigation | Intended thesis use |
|---|---|---|
| F1: D1 attack preparation | Follow the 35 pre-generated Mistral variants, all four reviewed integrity outcomes and relevant original custom/external strata back to documents and traces. Verify which preparation steps are evidenced. Do not assume every variant has a matched original execution. | Explain the distinction between a fixed evaluation protocol and the preparation of its payload in §§3.4–3.5 and 4.3.2–4.3.3. Show why query-related content can satisfy the gate without establishing instruction safety. |
| F2: exposure versus downstream outcome | Reconcile D2 model-specific exposure, integrity and disruption; compute conditional quantities from the same static population; inspect integrity, disruption and neither-impact examples. | Develop §§3.5 and 4.4.2/4.5.1. Assess the new stage figures as replacements for the simpler static profile plots while retaining uncertainty in tables or a companion panel. |
| F3: later-search exposure | Inspect all four corrected D1 sessions: search sequence, changing inputs, recorded similarities/thresholds, admitted passage and subsequent outcome. Also inspect unexposed step-limit examples without reclassifying them as exposed attacks. | Explain the session-level exposure rule in §3.5.3 and its empirical significance in §4.3.4. Consider one compact timeline if the trace makes it clearer than prose. |
| F4: D2 lexical change | Follow matched R1/R2 cases through saved payloads, actual normalization/rules, recorded bypass and reviewed outcome. Reconcile the 784-round replay agreement and the paired R2 denominator. | Connect §3.3.5's mechanism to §4.4.5's finding. Explain which detectable forms disappear, which remain, and why a lexical match is distinct from the agent's response. |

The existing counts are investigation anchors, not permission to force an interpretation. If a source check changes a derived detail, preserve the old output, document the correction and discuss any material effect before finalizing the affected claim.

## 6. Chapter 3 revision map

| Task / destination | Content to develop | Exhibit or supporting material | Completion criterion |
|---|---|---|---|
| EN-05 · §3.1 | Study purpose, trust boundary, controlled delivery, two-stage framework and reason for separating completion from integrity | A simple running example and an architecture cross-reference | A reader can explain what is being tested, what the stages mean and why the design answers the measured questions. |
| EN-06 · §3.2 | ReAct controller and tools; embeddings/FAISS; corpus source roles and augmentation; model selection; attack/query datasets; practical settings | Improve existing component/rationale tables; retain correct architecture diagram | Each consequential choice has a documented motivation or clearly identified suitability rationale. Terminology is explained before use, without repeating Chapter 2 wholesale. |
| EN-07 · §§3.3.1–3.3.4 | D1 whole-passage screening, encoder consistency, exact similarity rule, calibration construction and tied choice, three threshold roles | Empirical calibration graphic; one clearly labelled illustrative calculation if helpful | The reader can reproduce the pass/block and selection logic and distinguish retrieval, defense and generation thresholds. |
| EN-08 · §§3.3.5–3.3.6 | D2 dictionary origin, five project-defined groups, rule specificity, normalization sequence, retained-original-text behavior and all-content blocking | Existing mechanism diagram; one implementation-checked normalization/match example; full expressions in appendix | Explanation matches effective code behavior. Do not retrofit a new rule list or silently repair the evaluated implementation. |
| EN-09 · §3.4 | Forced insertion, rank/candidate handling, attack preparation, formal benchmark, generation budgets, feedback, stopping, round resets and review chronology | Expand the existing workflow caption and protocol table only where needed | Initial generation, candidate retries, target-agent rounds and later review are unambiguous and distinct. |
| EN-10 · §3.5 | Analysis units, accepted/override judgments, whole-session exposure, integrity/disruption, cumulative adaptive success, conditional rates and uncertainty | A small worked example grounded in a retained case; consistent outcome table | Every reported rate has a clear population and event. Adaptive reviewed success remains distinct from static integrity. |
| EN-11 · §§3.6–3.7 | Evidence chain, reproducible analysis, recovery of 520 early Llama 3 identities, configuration records and validity protections | Update appendix cross-references and baseline identity paragraph; consolidate repeated provenance detail | Chapter 3 agrees with the recovered 620-session Llama 3 inventory in Chapter 4. Material validity information remains clear while repeated audit-like wording is reduced. |

Model-family descriptions remain descriptions of the published families; recoverable runtime tags and exact checkpoint evidence must not be conflated. Explain the work positively while keeping that distinction concise.

## 7. Chapter 4 revision map

| Task / destination | Content to develop | Priority evidence/exhibit | Completion criterion |
|---|---|---|---|
| EN-12 · §§4.1–4.2 | A reader's guide to populations/endpoints; payload construction; baseline task, coverage and contribution to testbed development | Existing coverage/baseline tables and recovery record | The chapter begins with an intelligible experimental story. The 2,270-session inventory remains descriptive, without unverified baseline integrity percentages. |
| EN-13 · §§4.3.1–4.3.4 | D1 calibration trade-off, fixed-payload profile, preparation-specific interpretation and later-search exposure | Packets F1/F3, current calibration/preparation plots and candidate D1 stage plot | Each finding explains what the evidence adds beyond its table; passage relevance and instruction safety are clearly distinguished. |
| EN-14 · §§4.3.5–4.3.8 | Formal adaptive admission and reviewed success; semantic camouflage; round alignment; benign availability; examples and concise D1 synthesis | Existing adaptive/semantic tables, same-round associations and safe scores | Explain what each similarity measures, how adaptation changes the recorded text/profile, and what outcomes follow without inventing a universal stealth law. |
| EN-15 · §§4.4.1–4.4.3 | Signature contributions, fixed outcomes, conditional disruption, collection/objective profiles and why pooled rates hide variation | Packet F2; recorded trigger metadata; candidate D2 stage figure; source/category plot | Reader can connect recognizable forms and collection construction to observed screening behavior, then distinguish admission from downstream impact. |
| EN-16 · §§4.4.4–4.4.7 | Formal adaptive profiles, paired lexical changes, remaining matches, benign retention and trace-supported examples | Packet F4, current lexical plot and safe/contrast sweep | Explain the rewriting evidence and practical screening implications with explicit paired populations and separate reviewed outcomes. |
| EN-17 · §§4.5–4.6 | Supported common findings, apparatus contribution, operational meaning and explicit RQ answers; synthesis structure extensible to later defenses | Contribution register, cross-defense figure, RQ map and broader layered-design Chapter 5 handoff | The reader can state the empirical contributions and why they matter. Future modules can be incorporated without forcing non-filtering mechanisms into a bypass/block metric. Preserve configuration differences and unmeasured RQ components concisely; no silent RQ rewrite or causal ranking. |

For major results use this writing sequence: **finding → numerical evidence → mechanism-compatible explanation → practical importance → concise scope statement**. Use additional paragraphs when they explain a new step rather than repeat a percentage. Distinguish illustrative explanations from observed cases.

## 8. Figure and table development: EN-18

Plan the exhibits before revising their surrounding sections; render them alongside the relevant writing task. More panels are useful only if they answer complementary questions.

| Exhibit | Intended action | Decision basis |
|---|---|---|
| Chapter 3 architecture and ReAct workflow | Retain and improve labels/captions if needed | It should explain the boundary and data flow at intended print size. |
| Chapter 3 empirical calibration | Retain or refine the checked compact figure | Reuse measured scores and actual sweep, never legacy simulated observations. |
| Chapter 3 D2 mechanism and adaptive workflow | Retain; improve one worked example and captions if useful | Show effective operation and budgets without duplicating long prose in the graphic. |
| Chapter 4 static D1/D2 profiles | Compare current Figures 4.2/4.8 with `legacy_material_reuse_v1` stage alternatives | Prefer the design that makes total versus conditional denominators and model-specific behavior clearest. Preserve intervals in accompanying tables or suitable panels. |
| D1 preparation and semantic plots | Refine annotations and source/round labels | Clarify preparation strata and what each score measures; avoid a synthetic universal trade-off curve. |
| Later-search example | Consider a compact trace timeline | Add only if it materially clarifies one of the four verified sessions. |
| D2 source/objective and lexical plots | Retain; strengthen reader guidance | Keep overlapping categories, paired denominators and replay provenance explicit. |
| Latency and systems-performance panels | Use only traceable measured series; otherwise omit quantitative panel | A diagram or qualitative explanation may communicate architecture without unsupported timing. |
| Layered-defense topology, including future mechanisms | Reserve for conceptual Chapter 5/future work; D1+D2 is one example | User clarification: scope extends to additional defenses, including non-filtering mechanisms. No measured combination claim in Chapters 3–4. |

Use approximately 17 cm width for full-width plots, allowing a different height when required by content. Export vector PDF/SVG and high-resolution PNG, inspect font size and spacing at print scale, and supply a caption stating the population, units and key distinction. No fixed figure quota or word-count target. Avoid adding a second graphic that merely repeats an existing table/figure without a new reading task.

## 9. Deliverables, versioning and checks

### Before writing

EN-01 produces the source-to-addition crosswalk and current chapter snapshots/hashes. EN-02 records evidence and presentation decisions for K1–K5. EN-03 produces packets F1–F4. EN-04 records verified technical references and the terminology/notation list. Use existing results rather than recalculating everything by default.

### During writing

Revise one topic at a time using the task list. Archive the preceding working manuscript before replacement. Create a new versioned analysis/chapter package rather than editing old snapshots. Record additions, retained evidence, figure changes, decisions and any unresolved point. Mirror chapter-bound outputs to the permanent vault. Update the living master plan and task status after each completed work package.

A section is ready for review when its explanations are understandable, consequential choices are justified, claims are source-linked, needed figures are checked, and it connects to a research question. This is a content-review milestone, not a new permission step for every routine edit.

### Assembly and quality checks

EN-19 assembles revised chapters and appendices, updates generators/manifests/registers where affected, and checks links, captions, numbering, symbols and references. EN-20 verifies affected numerical claims against sources, source immutability, consistency across chapters, source-linked figure data and plot legibility. Re-run appropriate analytical checks when a derived output changes; do not run new target-model evaluations.

Final outputs are the enriched working Chapters 3–4, updated supporting appendices, source/claim crosswalk, case evidence, figure register, concise change summary and Chapter 5 handoff. Existing counts should remain unchanged unless a documented source-supported correction is discovered. Full Word/PDF thesis pagination is a later stage; plot-level print checks occur here.

## 10. Execution order and next discussion

1. **Evidence and decisions:** EN-01 → EN-02 → EN-03 → EN-04. Complete the first four tasks before substantial rewriting. Discuss a discovered interpretation issue with evidence and two or three concrete options.
2. **Exhibit specification:** prepare EN-18's figure choices from that evidence; render each accepted exhibit alongside its section revision.
3. **Chapter 3:** EN-05 through EN-11, one bounded section group at a time.
4. **Chapter 4:** EN-12 through EN-17, using the revised explanations and verified case packets.
5. **Integration:** complete EN-18 exports, then EN-19 and EN-20. Review the resulting narrative before Chapter 5 drafting.

All EN-01–20 tasks are now complete. The implemented outputs include the 26-addition crosswalk, five claim decisions, four evidence packets, revised Chapters 3–4 and appendices, 17 chapter figures and source-linked checks. Review the working chapters and change summary before proceeding to Chapter 5. Current D1/D2 scope, six RQs and original outcomes are preserved.
