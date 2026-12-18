# Chapters 1–2 completion package

Completed on 15 November 2026 for the University of Ruhuna CSC4046 thesis, **Evaluating Adaptive Prompt Injection Attacks and Defense Mechanisms in Agentic RAG Systems**.

## Working outputs

- `CHAPTER_1_INTRODUCTION.md`: university-structured Background, Problem Definition and Scope; aim/objectives, six approved questions, contributions, beneficiaries and boundaries.
- `CHAPTER_2_RELATED_RESEARCH.md`: foundations, agent interaction, attacks, seven defense subsections, evaluation and comparative synthesis.
- `MASTER_BIBLIOGRAPHY.md`: 52 active APA author–date reference entries, all used by Chapter 2 and covering the Chapter 3 references.
- `figures/`: three visually inspected conceptual illustrations, with 600-dpi PNG plus vector PDF/SVG. They illustrate mechanisms/design rather than new empirical results.
- `research_questions.json`, `research_question_map.csv` and `RESEARCH_QUESTIONS_AND_OBJECTIVES.md`: current questions, old wording, objectives and supporting Methods/Results sections. D22 records the user's approval.
- `CHAPTER_4_RESULTS_ALIGNED.md`: reporting-only alignment of RQ1 interpretation and §4.6; empirical sections/tables remain unchanged.
- `Thesis_Master_Plan.md`: completed-task record and the next writing stage.

Root chapters in the thesis folder are the working versions. This package and its vault mirror preserve their versioned sources, checks and supporting artifacts. Chapter reference subsets are drafting aids; the final thesis uses the unnumbered master reference section.

## Verification and evidence

`verified_sources.json` and `LITERATURE_VERIFICATION.md` record checked authors, title, publication/version status, source URL, claim scope and locators. Original proceedings/paper records and official model/data/software documentation supply the evidence. Core method/results sections were inspected for the key security comparisons; not every source was read cover to cover. The Youden reference was carried forward from the earlier checked methodology record. `SEARCH_AND_SELECTION_LOG.md` describes the actual targeted narrative review rather than an invented systematic-review protocol. `citation_claim_register.csv` links 69 cited contexts to that registry.

`UNIVERSITY_REQUIREMENTS_MAP.md` maps the locally provided `thesis_format.md` to the two chapters. The available file provides content/structure requirements; it does not establish additional font, margin or length rules. Final Word/PDF layout, front matter and the abstract are later whole-thesis work.

`inputs/` preserves previous chapters, bibliography, decisions, plans and guidance. `input_snapshot_hashes.json` protects the initial snapshots; `additional_input_snapshot_hashes.json` covers the later preserved knowledge indices/synthesis. `source_manifest.json` carries forward 4,649 protected empirical/analysis files from the preceding enrichment package. No raw result, trace, reviewed label or included population is changed. No evaluations, new embeddings, model inference, judges or cloud tasks were run.

`validation.json` records content, reference coverage, question consistency, exported figures, original evidence hashes and mirror checks. The validation supports a traceable working manuscript; it is not an independent experimental replication or final submission-layout approval.

## Rebuilding the writing artifacts

The Python authoring sources preserve citation markers and resolve them through `references.py`. Run `write_foundations.py`, `write_attacks_evaluation.py`, `write_defenses_synthesis.py` and `write_introduction.py`, followed by `assemble_chapters.py` and `integrate_reference_rq.py`. `build_figures.py` requires the project plotting environment. `verify_completion.py` checks the completed package without executing an evaluation. `align_research_questions.py` records the original one-time wording decision and should not be rerun as an ordinary build step. Preserve snapshots and use a new versioned package for substantive later revisions.
