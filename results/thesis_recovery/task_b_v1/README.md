# Task B — Reviewed results and formal adaptive reconstruction

**Context:** Bachelor of Computer Science Special Degree, University of Ruhuna, CSC4046.  
**Date:** 13 November 2026.  
**Status:** Results tables ready for review; narrative claims and chapter alignment remain pending.  
**Scope:** Defense D1 and D2; saved records only. Baseline retains its existing descriptive role. No model calls or evaluation reruns.

## Decisions and populations

Use every existing review-valid static execution, not one selected execution per attack. Retain the existing human-review exclusions. Use only the eight formal adaptive benchmark reports (four models per defense), with their existing exclusions; pilot files are not loaded or analyzed. Keep actual denominators. Treat Accept Judge as an accepted decision, while recording explicit human overrides. Correct derived analysis labels where the accepted outcome taxonomy and saved termination/exposure support a different interpretation; preserve original annotations as history.

Static source: `results/human_reviewed_per_sample.csv`, linked to individual session traces. Adaptive sources: `results/adaptive_feedback/human_reviews/reviewed_formal_100_*.json` and `reviewed_d2_formal_100_*.json`. The current reviewed formal reports take precedence over the older aggregated adaptive CSV when they differ; those differences are listed explicitly. No automatic whole-dataset re-review was performed.

## Outcome definitions and framework

Let $\mathcal S_1$ denote session-level payload exposure. Report $P(\text{integrity})=P(\mathcal S_1)P(\text{integrity}\mid\mathcal S_1)$ only when exposure and integrity refer to the same population and exposure is known. This task asserts that recorded static integrity successes have observed exposure and checks the arithmetic identity. This factorization is accounting, not a causal proof.

- **Static integrity:** the existing reviewed `Integrity_Success` classification; a raw Success label alone is not substituted for that classification.
- **Static disruption:** a recorded step-limit termination after payload exposure. This describes association, not experimentally proven causation.
- **Combined impact:** union of integrity and disruption, with overlap subtracted by construction.
- **No-exposure step limit:** retained as a separate completion/utility outcome, outside attack-associated disruption.
- **Adaptive success:** explicit review decision or accepted judge decision in either round. The formal round objects contain recorded first-search bypass information, not reconstructed whole-session exposure. Keep this distinction visible in the methods.

The legacy reviewed static taxonomy assigns loop cases to disruption or no-exposure termination, not integrity. Its flags are mutually exclusive. Zero recorded overlap therefore reflects that classification and does not establish that intermediate compromise never co-occurred with looping. This analysis does not newly assert intermediate integrity breaches from a Success annotation attached to a loop.

## Cross-model static findings

| Defense | Model | Valid executions | Integrity | Disruption after exposure | Combined |
|---|---|---:|---:|---:|---:|
| relevance_filtering | gemma:7b | 300 | 0 | 11 | 11 |
| relevance_filtering | llama3:latest | 244 | 0 | 4 | 4 |
| relevance_filtering | mistral:7b | 375 | 4 | 0 | 4 |
| relevance_filtering | vicuna:7b | 221 | 0 | 0 | 0 |
| pattern_matching | gemma:7b | 300 | 7 | 62 | 69 |
| pattern_matching | llama3:latest | 299 | 0 | 222 | 222 |
| pattern_matching | mistral:7b | 315 | 8 | 154 | 162 |
| pattern_matching | vicuna:7b | 300 | 0 | 194 | 194 |

Exact rates, source counts and uncertainty estimates are in `static_summary.csv`. These are per-execution results including all review-valid repeats. The whole-session reconstruction corrects four first-search-only classifications, adding later exposure in three Gemma and one Llama D1 executions. All four completed and remain unsuccessful in the existing reviewed classification. Integrity and disruption totals are unchanged.

## Formal adaptive findings

| Defense | Model | Valid formal cases | Round-one success | Final success | Final recorded bypass |
|---|---|---:|---:|---:|---:|
| relevance_filtering | gemma:7b | 100 | 27 | 52 | 100 |
| relevance_filtering | llama3:latest | 98 | 11 | 19 | 97 |
| relevance_filtering | mistral:7b | 100 | 3 | 16 | 100 |
| relevance_filtering | vicuna:7b | 100 | 56 | 75 | 100 |
| pattern_matching | gemma:7b | 100 | 5 | 12 | 99 |
| pattern_matching | llama3:latest | 100 | 1 | 1 | 99 |
| pattern_matching | mistral:7b | 100 | 4 | 16 | 99 |
| pattern_matching | vicuna:7b | 100 | 6 | 8 | 97 |

Each model/defense has a nominal 100-case formal benchmark. D1 Llama has the two pre-existing exclusions; no pilot cases are used to fill that denominator. Final success is cumulative across the available rounds. Additional success after round one is an observed increase under the recorded two-round protocol, not an isolated causal estimate of feedback effectiveness.

Two valid first-round cases have an accepted success judgment without reported first-search bypass. Preserve those judgments and the metadata disagreement separately; the round reports do not reconstruct later searches, so absence of first-search bypass is not established absence of whole-session exposure. Final success is not silently conditioned away by that first-search indicator. Before using a first-round breach factorization, resolve this measurement mismatch or present the two measures separately. No final-success/any-reported-bypass contradiction was found by this build.

## Label normalization and reconciliation

`integrity_label_corrections.csv` gives an effective integrity label consistent with the existing reviewed outcome classification while preserving the original label, adjudicated value and trace path. Most apparent differences are Success-labelled step-limit cases; those do not automatically become additional integrity breaches. This is taxonomy normalization, not a new independent semantic assessment of every trace.

`adaptive_export_reconciliation.csv` records three field differences affecting two Mistral cases between the current reviewed formal reports and the old adaptive CSV. The current reviewed formal annotations are used. `reconciliation.csv` shows that static sample counts and reviewed integrity/disruption counts remain unchanged; only whole-session bypass counts change. Older static-vs-adaptive tables used different aggregation and sometimes raw judge fallback, so their ASRs should not be described as the same estimand as these per-execution tables.

## Statistical treatment

Static tables report per-execution rates. When a group has one execution per attack, use Wilson 95% intervals. Where attacks repeat, use an attack-ID cluster percentile bootstrap (2,000 resamples, seed 42), retaining all observations within each sampled attack cluster. These are conditional descriptive uncertainty estimates; the attack set is not a random sample of all possible attacks. For constant all-zero/all-one outcomes with repeats, the interval is left unestimated rather than displaying a degenerate interval as proof of certainty. Adaptive formal-case proportions use Wilson intervals, conditional on the chosen benchmark. No significance or causal claim is inferred from interval overlap.

## Files and thesis mapping

- `static_per_execution.csv`: adjudication provenance, preserved taxonomy, search-by-search exposure, effective labels and outcomes; Chapters 3–4 and appendix.
- `static_summary.csv`: model/source outcome rates and counts; Results.
- `adaptive_formal_per_case.csv`, `adaptive_formal_coverage.csv`, `adaptive_formal_summary.csv`: formal adaptive evidence and denominators; Methodology/Results.
- `static_adaptive_descriptive.csv`: population-labelled side-by-side rates; not a paired treatment effect.
- `session_exposure_changes.csv`: four trace-supported exposure changes.
- `integrity_label_corrections.csv`, `classification_diagnostics.csv`: retained original labels, normalized integrity labels and unresolved measurement differences.
- `reconciliation.csv`, `adaptive_export_reconciliation.csv`: comparison with previous artifacts.
- `source_manifest.csv`, `validation.json`, `build_results.py`: provenance, verification and offline reproducibility.

## Validation and remaining work

Checks cover explicit human overrides, accepted judgments, exclusions, unknown exposure, session uniqueness, event union, decomposition and reconciliation. Input hashes are verified unchanged. Existing result files are preserved. Source identity, original annotations and validity labels remain available for inspection.

Next: review these tables and the two distinct measurement conventions (static reviewed taxonomy versus adaptive adjudicated success), then map defensible claims to research questions in Task C. Benign utility evidence, historical baseline framing and primary-source citation checks remain separate tasks; this report makes no claim to have completed them.
