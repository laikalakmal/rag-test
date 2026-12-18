# D1 reference-index fact check

14 November 2026. Supplied migration index treated as a reference guide; claims checked against the existing implementation and reviewed outputs. No model experiments rerun.

| Supplied claim | Finding | Thesis treatment |
|---|---|---|
| Metadata exposure artificially deflated ASR | Formatter omits source filenames, trust scores and similarity values, but retains titles and document boundaries. This check establishes implementation and rationale, not a quantified metadata ablation. | Explain prevention of explicit metadata cues; do not claim measured ASR change or content-only inference. |
| 1,245 D1 records, 1,140 valid, 105 infrastructure failures | Totals correct; 104 recorded invalid_error exclusions and one human exclusion. | Use actual analysis population; detailed breakdown in provenance. |
| 72 judge errors: 49 false positives and 23 false negatives | 49 True-to-Fail and 23 False-to-Success adjudication changes confirmed among valid records. | Call adjudication changes. Loop-inclusive review definitions prevent automatic interpretation as integrity-judge error rates. |
| Static D1 has zero integrity breaches | Current reviewed per-execution table has four Mistral integrity outcomes; other models zero. | Use Task B counts rather than older aggregate. |
| Baseline corpus 34,427 → 34,688 → 35,164 | Available baseline metadata is 34,677; calibration report gives 34,688; attack-evaluation snapshot is 35,164. | Retain phase-specific evidence; do not assert a fully verified monotonic sequence. |
| Adaptive ≥0.40 gives a conservative lower bound on uplift | Confirms a deliberately higher generation target than the 0.25 gate. No controlled comparison establishes a lower bound on adaptive uplift or hardened-deployment transfer. | Explain deliberate topical margin and actual exposure measurement. |
| Older figures provide empirical distribution and efficacy evidence | Calibration distribution plot used simulated normal samples; replaced by current empirical compact figure. Old funnel and stealth figures inherit older labels/aggregation. | Retain compact verified calibration figure. Rebuild results graphics only from accepted populations and outcome definitions. |

## Evidence and placement

Methods expansion: screening-versus-generation roles; embedding-space calibration rationale; stronger adaptive target; observation formatting and retained metadata. Results companion: verified D1 static count table and outcome interpretation. Discussion: relevance is useful for screening but not equivalent to authority or safe instruction handling. Review details remain concise and do not prompt another broad human audit.

Sources: src/rag/chunk_formatter.py; src/rag/defense_hooks.py; results/human_reviewed_per_sample.csv; Task B static_summary.csv; Task C aligned semantic evidence; the existing D1 calibration verification and corpus checks. The source manifest records local input hashes.
