# Methodology §3.3 — defenses and calibration

14 November 2026. Status: ready for review. Continues §§3.1–3.2 v3. Original manuscript and empirical inputs remain unchanged.

## Deliverable and writing plan implemented

DRAFT.md contains six subsections: defense placement and rationale; D1 mechanism; D1 calibration; distinct threshold roles; D2 normalization and rules; blocking and interpretation. Includes one Mermaid process diagram, three methodological tables plus a calibration-input table, mathematical definitions and explanatory examples. Final numbering and APA bibliography integration remain pending.

The draft explains selection and practical value rather than presenting a chronological audit. Calibration is nested under D1 as agreed. Results interpretation preserves the accepted separation of bypass, integrity and completion. No D3/D4 findings or combined-defense effectiveness claims are introduced.

## Evidence map

| Section | Local primary evidence |
|---|---|
| 3.3.1 | src/rag/tools.py; defense_hooks.py; separate defense cohorts in Task B |
| 3.3.2 | RelevanceFilteringDefense in defense_hooks.py; session behavior established in Task B |
| 3.3.3 | experiments/threshold_analysis.py; attack_loader.py; saved clean/cross/sweep CSVs; Task C safe-query slice |
| 3.3.4 | tools.py; config/agent_config.yaml; adaptive feedback script; recorded threshold evidence summarized in Tasks A/B |
| 3.3.5 | PatternMatchingDefense and CANONICAL_SIGNATURE_CLASSES; configured enabled classes |
| 3.3.6 | rag_agent.py; chunk_formatter.py; defense metadata |

External sources are linked at their supported claims: OWASP LLM01 for broad mitigation context, Youden's original paper for the index, Python documentation for Unicode normalization. OWASP does not establish this project's exact five-group taxonomy. Current source describes available implementation; historical per-run behavior remains anchored to saved traces.

## Verified calibration interpretation

verify_evidence.py reads saved scores without importing model libraries. All 11 sweep rows reproduce exactly from 250 best-clean and 50 maximum cross-query scores. The highest observed criterion is tied at 0.25 and 0.30. Ascending-order first-maximum selection gives 0.25. This selection procedure supports the lower-tie explanation without claiming a separately documented predeclared preference or a global optimum.

The mixed 250-query set is not wholly benign. Safe-only usability uses its 142 safe-category records. The cross-query score is a maximum over an attack pool, not an independent attack execution. The script loads custom attacks and uses full_document or carrier fallback; absent a calibration-time serialized pool, the draft describes this code path without claiming an independently recovered full pool fingerprint. No independent holdout is asserted.

## D2 implementation detail for the appendix

The available canonical set has 25 expressions (5/5/6/7/2). Normalization removes backticks and collapses newlines before regex evaluation. Therefore some delimiter patterns depending on those original characters cannot operate as their raw-text appearance might suggest. The draft describes actual normalization and avoids claiming complete delimiter coverage. Preserve the executed implementation; do not patch it retrospectively and attribute unchanged benchmark outcomes to the patch. A future implementation revision can be discussed separately if needed.

DefensePipeline records hook exceptions and continues with the current candidate list; this is not a fail-closed guarantee. The prose only states all-content blocking when the hook reports that condition. Runtime implementation details can be documented in the appendix; they are not assumed to explain any outcome without trace evidence.

## Review and next step

No missing decision blocks this draft. Review §3.3, then proceed to §3.4 (attack delivery and adaptive feedback protocol). Before §3.5 and adaptive result interpretation, resolve I15's distinction between reviewed success and integrity-specific success. Retain existing human reviews and avoid a broad re-audit.

Files: DRAFT.md, this README, verify_evidence.py, source_manifest.json, signature_inventory.json, validation.json. All artifacts are mirrored to the thesis vault.

## Revision v2
Added Figure 3.D and explanatory caption to §3.3.3. Figure exports and provenance are in ../d1_calibration_figure_v1/. Prior v1 retained.

## Revision v3
Replaced the tall figure with compact two-panel v2 (17.02 × 8.13 cm); shortened caption and updated panel explanation. Full sweep retained as supporting detail.

## Revision v4 — pattern selection rationale
Added documented five-group organization and mechanism-level justification, phrase specificity, alternatives, boundaries and canary scope. Sources: defense_d2_implementation_plan.md and defense_d2_literature_review_and_design.md in the adaptive_attacks artifact directory, checked against defense_hooks.py. Their unsupported claims of official OWASP five-class taxonomy, O(1) regex complexity and guaranteed coverage are not adopted. The available git log records the D2 implementation/benchmark commit on 23 October 2026, which alone does not establish rule-freeze timing relative to all evaluations. User clarification on development/evaluation timing is pending; no fixed-before-testing claim has been inserted.

## Revision v5
Expanded D2 with verified implementation and evaluation detail; added Figure 3.E. Supporting Chapter 4 material and figure exports are in ../d2_detail_v1/. Rule-freeze chronology remains unresolved; no unsupported date claim added.

## Revision v6 — dictionary-origin clarification
Integrated the corrected dictionary-construction account following user approval. Distinguished broad literature context from unverified expression-level sourcing; explicitly noted the single-word pwned canary exception; described benign screening as evaluation rather than an unestablished iterative calibration process. Existing text retains the 342-query benign subset, separate 108 contrasts, normalized-copy processing, and qualified efficiency motivation. No guaranteed zero-FPR, full attack coverage, imported framework dictionary, linear-DFA, ReDoS immunity or measured-latency assertion added. Figure 3.E remains valid and unchanged. Source evidence: defense_hooks.py; D2 design documents; d2_rule_provenance_v1; Task C query slicing.

## Revision v7
Expanded D1 with screening/generation separation, embedding-space calibration rationale, deliberate adaptive relevance margin and metadata-cue control. See ../d1_detail_v1/FACT_CHECK.md and RESULTS_COMPANION.md for verified claims and results prose. Existing compact figures retained; no redundant plot added.
