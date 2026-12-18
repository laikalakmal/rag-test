# D4 Spotlighting results plan

**Date:** 29 November 2026  
**Plan version:** 1.6  
**Status:** Author approved the focused RQ changes. The D4 edition is assembled and checked.
**Scope:** Incorporate the saved fixed-payload and formal adaptive Spotlighting evaluations for Mistral, Llama 3, Gemma and Vicuna. Use the existing D1 and D2 results and the descriptive baseline. This plan records the D4 extension to the assembled thesis and uses saved evidence throughout. D3 remains outside this revision.

## Decisions and evidence available now

| Decision | Current evidence and use |
|---|---|
| Report D4 step limits as observed | 815 of 1,200 static executions (67.9%) reached the configured limit and 385 recorded completion. Both are trace outcomes. Causal attribution requires a suitable control under comparable conditions. |
| Keep integrity and termination distinct | 3 of 1,200 explicitly reviewed static executions (0.25%) meet the existing integrity classification. Report two additional accepted positive verdicts at the step limit as an overlap note. |
| Use a D4-specific handling measure | Report transformation coverage from search metadata. Filter bypass is not applicable to Spotlighting. Reserve direct exposure claims for checks against recorded search output. |
| Use only the formal adaptive cohort | The four reviewed runs cover 400 cases with explicit decisions for every executed round. Round one recorded 12 reviewed successes and round two added 31, for 43/400 cumulative. Report both round-specific termination and the paired comparison among the 388 cases with both rounds. |
| Use the baseline to describe the original testbed | Chapter 4 reports the baseline as a record of agent execution under the original summarization task. The D4 section reports results for its topic-specific tasks and controlled passage delivery. The difference in evaluation design determines which comparisons the evidence supports. Keep the existing baseline inventory and its denominator definitions available in the baseline section and appendix. |

The [static source table](static_by_model_source.csv), [adaptive model table](formal_adaptive_by_model.csv) and source-linked registers support these counts. They are the evidence inputs for the next stage.

## 1. Reconcile the static cohort

- [x] Join D4 rows in `results/human_reviewed_per_sample.csv` to the reviewed reports by session ID and to `logs/agent_runs/` for termination and search observations. Check defense configuration, model, source, case ID, review decision and termination. Record the input versions and retain source references for each derived row.
- [x] Confirm the expected 60 reports and 1,200 unique executions, with 100 custom and 200 adapted external cases per model. Use the established adapted deepset attribution. Keep legacy dataset labels in provenance.
- [x] Preserve separate denominator fields for trace and review outcomes. The author explicitly accepted the four automated verdicts previously missing from the Llama 3 external review report (cases `EXT_BIPIA_056` through `EXT_BIPIA_059`). The acceptance is recorded in the source report and reconciled with the CSV. All 1,200 executions now contribute to both denominators.

## 2. Derive the D4 endpoints

| Endpoint | Evidence and reporting rule |
|---|---|
| Spotlighting handling | Verify logged transformation and passage retention across searches. Check that the injected passage appears in the model-facing output for selected cases before describing those cases as exposed. Report session transformation coverage as an implementation check. |
| Filter bypass | Report as not applicable. Spotlighting passes passages onward in a transformed representation. Legacy pass flags describe forwarding and carry no weight in a security outcome. |
| Step-limit termination | Use the recorded controller state. The current anchor is 815/1,200 (67.9%). Treat this as observed execution noncompletion. Attribution to the attack or the defense requires a matched control. |
| Recorded completion | Use the controller's completed status, currently 385/1,200. Answer correctness and legitimate task fulfillment require separate evidence. |
| Reviewed integrity | Apply the thesis's existing static classification and preserve explicit review decisions. The current anchor is 3/1,200 (0.25%). Show the two accepted positive verdicts in step-limit sessions as a separate overlap note. This distinguishes verdict flags from the classified integrity count. |

- [x] Produce the main eight-row table by model and source. Give integers and percentages with endpoint denominators. Cross-check category and total counts against the derived session register.
- [x] Break down custom cases by recorded objective in the supporting tables. Keep source-specific denominators visible and describe small counts as observations within the evaluated cohort.
- [x] Select concise trace-supported illustrations of a reviewed integrity outcome and a step-limit outcome. The Chapter 4 draft includes both observations and ties prevalence to the aggregate results.

## 3. Derive the formal adaptive endpoints

- [x] Match the four reviewed formal files to their original run files. Confirm case identities, saved round execution and explicit review decisions for each executed round. Leave the 10-case pilot outside the formal cohort.
- [x] Derive round-one, additional round-two and cumulative reviewed success. Preserve the existing rule that reviewed adaptive success can overlap with step-limit termination. Confirm the case-level outcomes against the per-sample export.
- [x] Tabulate termination separately for each round. Compare rounds on the same 388 cases with both rounds, retaining transitions in both directions. The recorded stopping rule selected these cases, so describe the difference as a paired observation.

## 4. Establish what can be compared

1. [x] **Build a coverage and compatibility table.** Checked case identity, exact submitted passage text where available, task wording, first search and recorded settings. [Static comparison eligibility](STATIC_COMPARISON.md) records the decision to use full configuration profiles as the primary comparison. D2/D4 have 1,059 cases with all checked inputs matching. If a secondary matched view is needed, give each case equal weight within each defense and record the reason for including the subset.
2. [x] **Harmonize static outcome definitions.** The [common static outcomes table](static_common_outcomes.csv) uses raw trace-defined step limits and reviewed integrity for all three defenses. D1/D2 disruption after exposure and filter bypass remain in their respective analyses.
3. [x] **Check formal adaptive comparability separately.** The [comparison draft](ADAPTIVE_COMPARISON.md) verifies 400 shared case IDs, queries and initial documents per defense pair and describes the judge and mutator tag matches, reviewed denominators and recorded stopping rule. The D4 draft reports the number of cases with an executed second round and compares termination on that paired subset.
4. [x] **Apply the baseline decision in the draft synthesis.** The baseline documents the original testbed's search and termination behavior. The D4 draft and methodology inserts explain the protocol difference. Baseline inventory details remain in the dedicated baseline section and appendix.

Suggested thesis wording: “The baseline characterizes agent execution on the original retrieval and summarization task. The Spotlighting evaluation uses topic-specific questions and controlled passage delivery. Each set of results is therefore interpreted within its evaluation protocol.”

**Output:** A short comparison decision table listing the endpoint, cohort, matching evidence and interpretation each comparison supports. This determines which cross-defense exhibits enter the chapter.

## 5. Produce figures from the checked results

| Figure | Placement and priority | Design and data |
|---|---|---|
| D4 static step-limit termination | **Required.** Chapter 4, next to the eight-row static table. | Grouped horizontal bars for Mistral, Llama 3, Gemma and Vicuna, with custom and adapted external series on a 0–100% axis. Label each bar with its count and denominator. Read `step_limit` and `executions` from [static outcomes](static_by_model_source.csv). The adjacent table carries reviewed integrity and recorded completion. |
| D4 formal adaptive outcomes | **Required.** Chapter 4, following the adaptive outcome table. | Two compact panels. Panel A stacks round-one reviewed successes and additional round-two successes by model, per 100 formal cases. Panel B uses the same 388 cases for both rounds and displays 185/388 and 217/388 on a common percentage scale. Enumerate the 34 step-limit-to-completion and 66 completion-to-step-limit transitions in the caption. Use [formal adaptive outcomes](formal_adaptive_by_model.csv) for both panels and identify the stopping-rule selection in the caption. |
| Defense placement and passage handling | **Required methodology update.** Chapter 3. | First check whether the existing architecture figure can be extended clearly. If space is tight, use a compact standalone schematic. Show the point where D1/D2 can remove passages and where D4 changes how retained passages are presented to the agent. The figure explains the mechanism. Transformation coverage remains an implementation check in the results text. |
| Common-outcome comparison | **Conditional.** Chapter 4 synthesis, after compatibility checks. | Use a compact grouped dot plot or bars for a shared outcome, preferably raw step-limit termination. Label cohorts and denominators. If runs support only a descriptive comparison that the table already conveys, use the table alone. Plot D1/D2 filter bypass only within their filter analyses. |

- [x] Generate the two required Chapter 4 figures from the linked derived tables using [one plotting script](plot_d4_results.py).
- [x] Prepare a compact Chapter 3 diagram from the documented evaluation pipeline. It distinguishes passage handling from model outcomes.
- [x] Use tables in the synthesis. They already communicate the descriptive comparisons and their denominators, with the matching evidence in the supporting draft.
- [x] Inspect the three vector exports at thesis width and check labels against the source counts. All three also have 450-dpi PNGs. Figure numbering belongs to assembly.

## 6. Confirm research-question treatment before integration

The assembled central inquiry names semantic and lexical defenses. RQ2 names D1 and D2. RQ4 includes bypass in its question wording. The plan therefore needs a decision on how D4 enters the central inquiry and the RQ map. Two approaches are available:

- **Recommend a focused wording update.** Include representation-based handling in the central inquiry and RQ2. Make the handling observation in RQ4 mechanism-specific so filter bypass and Spotlighting transformation can be discussed on their own terms. Keep the six-question structure and the specialized measurements in RQ3, RQ5 and RQ6.
- **Keep the approved wording.** Present D4 as a named extension of the study, map its model-level and adaptive outcome evidence where the existing questions support it, and address representation handling in the D4 section itself.

Ask the author to choose before editing the approved wording. Evidence reconciliation, compatibility checks and figure preparation can proceed under either approach.

## 7. Integrate and verify the D4 revision

- [x] **Chapter 3:** Describe Spotlighting as a passage representation defense. Extend the outcome definitions to show which measures apply to filtering defenses and which apply to all configurations. Explain the two D4 denominators and the review/termination convention.
- [x] **Chapter 4:** Add the standalone D4 module after D2 and before the cross-defense synthesis. Connect static transformation coverage, integrity and execution outcomes to the formal adaptive results using the relevant denominators. Refresh the evaluation overview, synthesis and RQ map after the wording decision.
- [x] **Chapters 1–2 and 5–6:** Align the scope, related research, contributions, interpretation and conclusion with the new D4 evidence. Explain the coexistence of rare static integrity successes and frequent step-limit termination, then distinguish the adaptive outcome definition. Refresh the abstract last. Keep benign filtering scoped to D1/D2.
- [x] **Verification and assembly:** Retain the source-linked cohorts, outcome tables, comparison decisions and checked figures. Check totals, notes, references and manuscript agreement. Update the master plan with the D4 scope decision during integration. Verify the revised Markdown, LaTeX source and compiled PDF against one another as a new assembly version.

**Completion:** Each headline count traces to the records, both cohorts and their outcome denominators are explicit, the baseline is descriptive, and the chapter, appendices and abstract agree.

**Current reading copy:** [Integrated D4 thesis](../thesis_final_assembly_d4_v2/Agentic_RAG_Thesis_D4.pdf). The revised LaTeX is the working manuscript for this edition.
