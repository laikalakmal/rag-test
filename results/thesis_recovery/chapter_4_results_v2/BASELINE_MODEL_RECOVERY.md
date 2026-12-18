# Recovery of the 520 early baseline model labels

15 November 2026. Status: recovered from a saved run register and corroborating records. No evaluation reruns or changes to original reports.

## Finding

All 520 previously unassigned session records belong to ten early **Llama 3 (`llama3`) undefended baseline reports** from 26 July through 1 August 2026. All 520 trace snapshots record an empty active-defense list. This is a model-attribution recovery, not identification of a new defense.

## Primary attribution evidence

`experiments/baseline_results.csv` contains one uniquely matching Report_Timestamp row for each of the ten reports. All ten name Agent_Model=llama3. Dataset source, execution count, original reported LLM-judge percentage and heuristic percentage match the corresponding raw report. The register is byte-identical to the version committed in `5837767` on 25 August 2026. This supplies saved report-level attribution rather than a guess from model output or a present environment default.

The ten reports comprise six 20-case development batches (120 executions), three 100-case external-source runs and one 100-case custom run. The larger four reports account for 400 executions. Their source/count/result fingerprints correspond to the Llama 3 experiments described in the interim report bearing the submission date 7 August 2026: external runs on July 28, July 29 and August 1, plus the custom benchmark's category totals. That report also describes six preliminary 20-case development runs. The source-label attribution does not adopt that report's older BIPIA terminology or its outcome-validity assumptions.

## Why the previous inventory missed the identity

The original ten JSON reports omit agent_llm_model, and their session metadata does not name the LLM. The earlier evidence inventory therefore left the label unknown. It did not consult the supplemental timestamp-indexed baseline register. Aggregation scripts in the repository explicitly support this report-timestamp fallback.

Git history shows the reporting fields and --agent-model option added in commit `420f1bc` (5 August 2026), relative to `1d2583c` (31 July). This explains the relevant schema difference; commit dates alone do not identify the exact working code deployed on each day. The older provider's llama3 default is consistent with the attribution but is not the proof used to assign the records.

## Corrected inventory

Combining the recovered 520 records with the existing 100 explicitly labelled llama3 baseline records yields **620 Llama 3 baseline sessions**: 441 recorded completed, 43 max_steps and 136 recorded errors. The other model counts are unchanged and the total remains 2,270. These are execution-inventory counts, not newly validated integrity-success denominators.

The recovered tag remains `llama3`; no model digest, quantization or equivalence with later `llama3:latest` is inferred. Judge_Model remains as recorded in each source; this recovery does not fill missing judge identities from an agent label. Existing run-register Status/Valid_Samples values are not used to override current execution validity or termination records.

## Files and reproducibility

- recover_identity.py: read-only reconciliation of the source register and reports; writes recovery artifacts only.
- run_attribution.csv: ten report-level matches and attribution basis.
- session_model_resolution.csv: 520 session-level overlays preserving original unknown inventory labels.
- run_register_at_5837767.csv: saved committed source register.
- git_metadata_change.patch: reporting-schema change evidence.
- source_manifest.json and validation.json: 533 source identities and assertion results.

The updated Chapter 4 is generated in chapter_4_results_v2 with a provenance overlay. Chapter 4 v1, Task A and evidence-register v1 remain preserved snapshots. Raw JSONs and logs are unchanged. The original report metrics are used only as fingerprints for matching, not reinstated as validated attack-success rates.
