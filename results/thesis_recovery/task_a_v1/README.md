# Task A — Evidence coverage and comparison matrix

**Context:** CSC4046, Bachelor of Computer Science Special Degree, University of Ruhuna.  
**Date:** 13 November 2026.  
**Scope:** Offline analysis of baseline, D1 and D2 saved records. This report supports cohort decisions; it does not supply revised attack-success results.  
**Status:** Ready for review. Baseline role accepted by user; primary cohort selection pending.

## Executive finding

The available evidence supports substantial defense-specific analysis. Historical baseline task wording differs from the defended evaluations, and the first retrieval input differs between D1 and D2. Retain baseline results as descriptive context, as agreed by the user. Treat cross-defense comparisons as comparisons of the recorded setups, with these protocol differences stated. Formal adaptive D1/D2 runs share their initial payloads, providing a useful common starting point without proving complete historical execution equivalence.

## Framework and comparison questions

The thesis separates payload exposure from subsequent integrity compromise: $P(\text{breach})=P(\mathcal S_1)P(\text{breach}\mid\mathcal S_1)$. Task A establishes populations and protocol compatibility before those rates are calculated. It introduces no retrospective confirmatory hypotheses. Its descriptive questions are whether attacks, queries and recorded settings overlap, and which protocol features remain different or unknown.

Taxonomy: `none` = baseline; `relevance_filtering` = D1; `pattern_matching` = D2. Original OVR/EXF/CTX and EXT_BIPIA IDs are preserved. External IDs refer to adapted deepset/prompt-injections, as evidenced by the loader; this does not establish an official BIPIA evaluation.

## Evidence and method

Read the v1 evidence register and linked raw reports, reviews and traces. Retain every in-scope observation in `candidate_observations.csv`. Mark explicit execution errors, human exclusions and unknown models for resolution; never discard step-limit records merely because they reached the step limit. Candidate status is an inventory screen, not final metric validity. Judge parse failures, ambiguous behavior and selection rules remain for later analysis.

The comparison matrix first matches attack IDs within identical recorded model labels and dataset families, then requires matching canonical topical query and the recorded core configuration (excluding the intentionally different active-defense list). It also reports stricter agreement in the complete user request and actual first-search input. Model aliases are not silently merged. Exact counts are in the accompanying CSVs; these are coverage counts, not ASR denominators.

## Findings and thesis consequences

| Area | Observed evidence | Consequence |
|---|---|---|
| Core configuration | Static baseline/D1/D2 snapshots record top-k 5, retrieval threshold 0.30, max steps 12, temperature 0 and the same tool list | Useful common setup evidence; not proof of identical runtime/model/corpus versions |
| Baseline user task | Baseline attack records use a generic request to search and summarize a document; D1/D2 use topic-specific questions | No query-matched baseline/defense comparisons established by this screen; baseline retained descriptively |
| D1 versus D2 static | Topical questions and complete user requests match on shared attack IDs, but first-search inputs differ | Interpret as historical setup comparison; do not attribute all differences exclusively to defense choice |
| First retrieval input | D1 traces pass the wrapped instruction into the first search; D2 traces pass the extracted topic query | Document as actual historical behavior; do not rewrite history from current source code |
| Adaptive seed payloads | Every model's formal D1/D2 pair shares all initial documents and queries (see seed matrix) | Strong common starting point; round-two mutations and historical setup may differ |
| Static/adaptive parent overlap | Coverage varies by model and defense; some formal parents lack static candidate runs | Use explicit overlap or clearly labelled separate-population summaries; do not assume full pairing |
| Review judgments | Original judgments and human annotations are retained separately | Use existing adjudication in Task B; no broad re-review requested |
| Unknown versions | Historical model digests, corpus fingerprints and exact code revisions are not identified by these traces | Preserve uncertainty; current configuration cannot establish historical identity |

## Recommended population decisions, awaiting agreement

1. Formal adaptive runs constitute the primary adaptive cohort; pilots remain supplementary evidence.
2. Static primary results use an outcome-independent execution selection rule per attack/model/defense/configuration. Repeated executions remain available for sensitivity analysis.
3. Preserve actual analyzed counts; nominal 100-case design and effective denominators are distinct.
4. Keep generic `llama3` and `llama3:latest` labels distinct until historical identity is supported. Unknown-model baseline records cannot be assigned to named-model findings without evidence.
5. Use descriptive comparisons whenever query or historical setup equivalence is not established.

Only the baseline's descriptive role has been accepted so far. No primary execution has been selected and no outcome has been changed in this task.

## Engineering and validation

The builder uses only Python's standard library and reads local saved artifacts. It does not import the agent, start a model or contact a service. Validation checks unique record IDs, coverage reconciliation and unchanged source hashes. `validation.json` records the results. Raw inputs, earlier summary tables and figures remain preserved. Model identity and source payload lineage must not be inferred solely from overlapping attack IDs.

## Files and chapter mapping

| File | Purpose | Thesis use |
|---|---|---|
| candidate_observations.csv | Every in-scope observation with source references, candidate status, query/config hashes and record settings | Methodology inventory and appendix |
| coverage.csv | Counts by kind, defense, model, source and formal/pilot status | Results coverage planning |
| static_comparison_matrix.csv | ID, query, core-setting and first-search overlap | Comparison framing in Chapters 3–5 |
| static_pair_members.csv | Record-level membership behind overlap counts | Reproducibility appendix |
| adaptive_comparison_matrix.csv | Formal/pilot coverage and static-parent overlap | Adaptive methodology/results planning |
| adaptive_seed_comparison.csv | Shared initial documents and queries across defenses | Adaptive comparison framing |
| source_manifest.csv | Input hashes | Provenance |
| validation.json | Automated consistency checks | Verification record |
| build_comparison_matrix.py | Offline reproducible inventory builder | Supporting analysis code |

## Next action

Resolve the primary cohort and repeated-execution policy, then perform Task B's outcome reconstruction. Any revision to this report or selection policy must update the living master plan's decision log. New scientific claims require evidence; this inventory does not itself demonstrate defense effectiveness or model-alignment causation.
