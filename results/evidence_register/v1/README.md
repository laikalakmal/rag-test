# Evidence register v1

Offline inventory of saved evaluation reports, human review annotations, execution traces, and dataset definitions. No evaluation has been rerun and no outcome has been reclassified.

## Files
- observations.csv: one row per report observation, including benign observations; original raw/review paths and JSON pointers permit inspection.
- source_manifest.csv: source paths, byte counts and SHA-256 hashes.
- coverage.csv: record counts, not unique experimental sample sizes.
- summary.json: coverage totals and parsing/matching issues.
- build_register.py: repeatable offline builder; writes only this register and its vault mirror.

## Interpretation
The scope column marks baseline/D1/D2, unresolved defense identity, and other defenses. Other-defense records are inventoried only; they are not thesis findings. Formal/pilot classification for adaptive runs is based on filenames. Repeated attack IDs do not necessarily mean identical conditions; all executions are retained. Inclusion decisions remain pending. Raw judge and human annotations are preserved separately, with no adjudication performed in this step. The user confirms personally reviewing every case; the presence of a matching annotation is recorded separately from that statement. Missing annotations/settings are not inferred from current configuration. Empty trace paths for adaptive rows mean no session ID was provided at that report level; embedded round evidence remains available in the original report and raw_judge field. That field preserves full round objects, including payloads and responses.

## Boundaries
This register does not establish causal effects, fix aggregation, or select thesis cohorts. It records the evidence needed for those next decisions. Dataset provenance for EXT_BIPIA identifiers follows the inspected external loader, which uses adapted deepset/prompt-injections. Source originals and existing summary CSVs are preserved. Historical model digests are not claimed known.

## Verification
Unique record IDs and unchanged source hashes are checked during generation. Vault copies are byte-checked. No network or model calls are made.
