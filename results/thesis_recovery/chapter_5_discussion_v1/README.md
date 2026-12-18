# Chapter 5 Discussion package

**Academic context:** University of Ruhuna, Bachelor of Computer Science Special Degree Programme, CSC4046. **Thesis:** Evaluating Adaptive Prompt Injection Attacks and Defense Mechanisms in Agentic RAG Systems. **Completed:** 15 November 2026.

The chapter interprets the verified D1/D2 evidence through the six approved research-question themes. It explains the empirical contribution, relates the findings to primary research, discusses practical/operational issues and limitations, and develops a conceptual route for broader future defenses.

## Main artifacts

- `CHAPTER_5_DISCUSSION.md`: completed working chapter, mirrored at the thesis root and conventional artifacts folder.
- `CHAPTER_5_DISCUSSION_PLAN.md`, `CHAPTER_5_DISCUSSION_TASKS.md`, `progress.json`: living task/implementation record.
- `empirical_claim_register.csv`, `discussion_metrics.json`, `data/`: 16 interpretation anchors and unchanged copies of checked numerical tables.
- `literature_claim_register.csv`, `verified_discussion_sources.json`, `LITERATURE_COMPARISON_CHECKS.md`: 22 source-linked contexts and 15 rechecked primary-source records.
- `REFERENCES_CHAPTER_5.md`: chapter reference subset. All identities already occur in the unchanged 52-entry active master bibliography.
- `discussion_rq_map.csv`: links the exact D22-approved questions to Discussion sections and existing results/data.
- `figures/`, `figure_register.json`: one original conceptual architecture, inspected at compact proportions; 600-dpi PNG plus PDF/SVG. It is not an implemented combined-defense result.
- `CHAPTER_6_HANDOFF.md`: supported conclusion themes and future-work outline; Chapter 6 itself remains unwritten.
- `validation.json`, `completion.json`, `source_manifest.json`, `artifact_manifest.json`: checks, scope and file-integrity records.

## Provenance and boundaries

`inputs/` preserves the working Chapters 1–4, active bibliography, living records, supplied university guidance and six-question map before this phase. The older Discussion handoff is retained under a pre-D22 name because its unchanged-question note was superseded by the user's approved refinement. The current question wording is preserved; no new confirmatory hypotheses are invented.

The supplied university guidance requires discussion of implications in existing research, limitations, and practical/operational issues. These appear principally in §§5.7, 5.8 and 5.7.2–5.7.3 respectively, with literature connections throughout. Final whole-thesis Word/PDF layout is a later stage.

The source manifest carries forward 4,649 protected empirical/analysis files and additionally protects the 17 existing summary tables used here. Original results, review labels and populations remain unchanged. No evaluation reruns, model inference, embeddings, judges or cloud operations occurred. Chapter 5 includes bounded interpretation and proposed future architecture; it does not establish causal model-training effects, an isolated feedback treatment effect, filter-only speedups, full factual-answer retention, natural retrieval success or combined-defense efficacy.

Authoring sources retain citation markers and separate evidence from prose. `assemble_chapter.py` resolves them through the prior checked reference registry; it does not rerun its earlier workflow. `build_figure.py` uses the local plotting environment. `verify_chapter.py` checks writing/evidence consistency without invoking models. Preserve this version and create a new package for substantive later revisions.
