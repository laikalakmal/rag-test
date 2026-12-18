# Enriched Chapters 3 and 4

**Academic context:** Bachelor of Computer Science, University of Ruhuna, CSC4046. **Prepared:** 15 November 2026. **Status:** implemented working drafts; final user content review and submission typesetting remain separate.

## Deliverables

- CHAPTER_3_METHODOLOGY.md: deeper design/mechanism/analysis explanations, verified illustrative examples and baseline identity recovery.
- CHAPTER_4_RESULTS.md: fuller finding/evidence/significance explanations, preparation and conditional profiles, all later-exposure sequences and contrasting lexical-change examples.
- Both supporting appendices: retain prior complete evidence and add focused cases, search inputs and recovery provenance.
- SOURCE_ADDITION_CROSSWALK.md and data/source_addition_crosswalk.csv: 26 additions and their sources.
- CLAIM_RESOLUTIONS.md and data/timing_recovery.json: five claim decisions and bounded timing recovery.
- EVIDENCE_PACKETS.json / EVIDENCE_FINDINGS.md: original trace/report-linked examples and complete focused case material.
- VERIFIED_REFERENCES_AND_TERMINOLOGY.md: 12 inspected primary reference pages and endpoint vocabulary.
- FIGURE_INDEX.md / figure_register.json: 13 Chapter 4 figures plus four retained Chapter 3 figures, with PNG and vector exports. Two static plots are replaced and one actual-session timeline added.
- claim_register.csv, contribution_register.csv, research_question_map.csv and artifact_register.csv: prior checked registers retained with four refined source-linked claims.
- DISCUSSION_HANDOFF.md: empirical interpretation and conceptual future layered designs beyond D1+D2.
- inputs/: preserved pre-revision working chapters, appendices, master plan and planning documents.
- progress.json and CHAPTER_3_4_ENRICHMENT_TASKS.md: task outputs and implementation status.

## Reproduction

All operations use saved files. No model inference, fresh embedding computation, new judgments, benchmark reruns or cloud operations occur. On the existing workspace, run build_crosswalk.py, resolve_claims.py, investigate_evidence.py and verify_reference_record.py with system Python; build_chapter3.py then develops Methodology. Run build_enriched_figures.py with the project Python environment and MPLCONFIGDIR set to a writable temporary directory; build_chapter4.py develops Results. assemble_and_document.py then integrates the appendices, registers, terminology/caption cleanup and working mirrors. verify_enrichment.py checks the resulting package. manage_work.py handles snapshots and the completion journal. Reference-page verification is a documented human-readable record of the pages inspected during this execution; the script does not repeat browsing.

Inputs are the preserved chapter snapshots, checked Chapter 4 v2 data and specifically referenced original traces/reports/code. evidence_source_manifest.json records the 577 targeted original/derived inputs; upstream source validation checks the prior 4,647-input manifest as well. The conditional and lexical tables remain separate from the raw sources. Selected case records explain outcomes rather than redefine the analysis population.

## Interpretation and review

The static and adaptive endpoint definitions and actual denominators are unchanged. All six original RQs remain in the map. Neither recorded impact does not mean a verified correct answer. The normalization illustration is an implementation check, not a new attack evaluation. The numerical timing panels from earlier materials are not adopted without a measurement chain. Model-family descriptions support context, not an isolated causal explanation of looping. Future individual-defense modules and layered concepts can include non-filtering mechanisms such as spotlighting.

Markdown content and plot-level print layout have been checked. Complete thesis Word/PDF pagination, whole-document APA integration and user acceptance remain later review stages. Prior chapter versions and empirical sources are preserved.
