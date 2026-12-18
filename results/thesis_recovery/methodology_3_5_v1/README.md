# Methodology §3.5 — outcomes and analysis

14 November 2026. Status: ready for review. DRAFT.md contains nine subsections: analysis units; adjudication; static exposure; integrity/disruption; adaptive reviewed success; cumulative rates; two-stage interpretation; utility/semantic measurements; uncertainty.

## Measurement decision implemented for review

The user's accepted principles retain human review while separating integrity compromise from step-limit disruption. Formal adaptive annotations can mark step-limit outcomes as Success. Therefore the draft uses **reviewed attack success** for that preserved adaptive endpoint and **reviewed integrity** for the existing static integrity taxonomy. No review decision was changed and no automatic inference of adaptive integrity was made.

This resolves I15 at the level of an explicit proposed reporting definition. The wording is ready for user review, rather than silently treating broad adaptive labels as integrity-only. Final adaptive success cannot be renamed a formally verified union of integrity and disruption without equivalent event-level classifications. The draft accordingly preserves the reviewed endpoint and reports observable step-limit text alongside it.

## New offline views

- adaptive_summary_reporting_names.csv: exact Task B summary values with R1_Integrity/Final_Integrity prefixes replaced by R1_Reviewed_Success/Final_Reviewed_Success. Includes the corresponding conditional column name. Original Task B output remains preserved.
- adaptive_column_dictionary.csv: exact old-to-reporting column map.
- adaptive_case_observation_cross_tab.csv: case-level reviewed final success crossed with any recorded step-limit text. The two observations can come from different rounds; this is not a same-round integrity/disruption classification.
- adaptive_round_observation_cross_tab.csv: same-round reviewed success, step-limit text and recorded bypass comparisons.
- build_measurement_views.py: reproduces these views offline using only the standard library.
- source_manifest.json and validation.json: hashes and reconciliation checks.

## Evidence and verification

Primary local sources are Task B case/summary records, its source-linked reviewed taxonomy, defense metadata extraction in evaluator.py, and judge prompt in llm_judge.py. The Task B builder documents adjudication precedence, session exposure, Wilson and cluster-bootstrap calculations. Existing source outputs supply 2,354 valid static executions and 798 valid formal adaptive cases.

Checks confirm unchanged outcome values, case cross-tab totals, static integrity/exposure consistency, and union accounting. Source hashes are unchanged. The NIST confidence-interval page was checked for Wilson-method support and linked in the draft. No model call, evaluation rerun, or independent whole-dataset semantic re-review occurred.

Static mutually exclusive flags do not prove absence of intermediate overlap. Adaptive negative step-limit-text indicators do not establish successful completion. Same-round accepted success without recorded bypass remains retained; first-search data does not establish the entire session's exposure. These distinctions are explicit in the draft and prevent unsupported cross-population factorization.

## Figures and next step

A concise observation table serves this section better than a further workflow diagram; Figures 3.D–3.F already cover calibration and execution. Results graphics should use the updated endpoint names when regenerated. Prior companion drafts remain snapshots and should be read with these definitions when integrated.

Next: user review of §3.5 and the adaptive endpoint wording; then §§3.6–3.7, baseline/reproducibility and validity/provenance. Exact final table numbers and APA bibliography integration remain part of chapter assembly.
