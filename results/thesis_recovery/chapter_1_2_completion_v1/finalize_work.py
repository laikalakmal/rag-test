"""Record completion and update the living thesis workflow after content QA."""
from pathlib import Path
import hashlib, json, re, shutil
from workflow import P, V, DEST, mark, sync

validation=json.loads((P/'validation.json').read_text())
assert validation['status']=='pass'
mark('C12-12','Completed content/citation/figure/RQ checks; 52 references, 69 source-linked contexts, three inspected diagrams and 4,649 unchanged evidence files verified.',['validation.json','CHANGE_SUMMARY.md','README.md','completion.json'])

plan=(P/'CHAPTER_1_2_COMPLETION_PLAN.md').read_text()
plan=plan.replace("**State:** planned for immediate sequential execution under the user's instruction.","**State:** all 12 tasks complete; working chapters ready for content review. Final submission typesetting is a later stage.")
plan=plan.replace("Seek the user's decision before substantive RQ wording changes under the earlier agreement. Until that decision, retain the existing six questions and explain their measured coverage; the already accepted operational RQ5 remains documented.","The user approved refinement of all six themes to the completed evidence (D22). The new wording is installed in Chapters 1 and 4 and the live map; previous wording remains in the preserved crosswalk. The accepted operational RQ5 is retained.")
(P/'CHAPTER_1_2_COMPLETION_PLAN.md').write_text(plan)
shutil.copy2(P/'CHAPTER_1_2_COMPLETION_PLAN.md',V/'CHAPTER_1_2_COMPLETION_PLAN.md')

master=(V/'Thesis_Master_Plan.md').read_text()
master=master.replace('**Plan version:** 1.29','**Plan version:** 1.30')
master=master.replace('these proposals are not yet incorporated into the working chapters. The user requested this enrichment for both Chapters 3 and 4, with a plan and task list before execution. The [detailed plan](CHAPTER_3_4_ENRICHMENT_PLAN.md) and [EN-01–20 checklist](CHAPTER_3_4_ENRICHMENT_TASKS.md) govern that next work sequence.','the accepted additions are incorporated in Chapters 3–4 through completed EN-01–20. The [detailed plan](CHAPTER_3_4_ENRICHMENT_PLAN.md) and [checklist](CHAPTER_3_4_ENRICHMENT_TASKS.md) preserve the implementation record. Completed C12-01–12 now extend the same explanation and verification standard to Chapters 1–2.')
master=master.replace('| Approved RQ-to-evidence map; concise architecture illustration | Draft exists—alignment pending |','| Approved six-question map; contribution table; compact study-boundary figure | Complete working chapter; content review and final typesetting pending |')
master=master.replace('| Primary-source citation verification; defense taxonomy; study-positioning table | Draft exists—alignment pending |','| 52 checked primary references; four comparison tables; two conceptual figures | Complete working chapter; content review and final typesetting pending |')
master=master.replace('Use existing six research questions as the starting point. Task C must map each question to evidence and propose refinement or merging when a question promises unmeasured outcomes. Agree substantive changes before revising Chapter 1. Do not invent retrospective confirmatory hypotheses; label any new analysis questions as post-hoc.','The user approved refining the six existing themes to the completed evidence (D22). The current questions are in Chapter 1 and [the live evidence map](RESEARCH_QUESTION_EVIDENCE_MAP.csv); Chapter 4 answers them using unchanged observations. Earlier wording is retained in the versioned crosswalk. D22 supersedes D18 for current wording. Future substantive changes still require discussion. Do not invent retrospective confirmatory hypotheses; identify new exploratory analyses appropriately.')
master=master.replace('preserve original EXT_BIPIA identifiers for traceability, pending final terminology review.','preserve original EXT_BIPIA identifiers for traceability. Chapters 1–4 use the verified dataset attribution.')
master=master.replace('`artifacts/thesis_recovery/task_c_v1/README.md`; proposed six questions, claim register and detailed chapter map; wording approval pending','Original task-C register preserved; D22-approved current wording and Chapter 4 answers installed in `RESEARCH_QUESTION_EVIDENCE_MAP.csv` and `chapter_1_2_completion_v1/`')
master=master.replace('baseline execution context, common outcomes and unchanged-RQ coverage map','baseline execution context, common outcomes and D22-aligned RQ answers')
master=master.replace('| E1 | Complete Introduction and Related Research | C1,D4 | In progress | C12-01–12 in CHAPTER_1_2_COMPLETION_PLAN.md; verified primary-source review, university section map and preserved drafts; RQ wording decision requested |','| E1 | Complete Introduction and Related Research | C1,D4 | Ready for your review | All C12-01–12 complete; Chapters 1–2, 52-entry bibliography, approved six-RQ alignment, three figures and passed validation in `chapter_1_2_completion_v1/` |')
replacements={
'| Confirmed; wording pending |':'| Explained in Chapters 3–4; retained in Chapter 1 scope |',
'| Adapted deepset attribution proposed; original IDs retained | Mapped in C1; wording review pending |':'| Adapted deepset attribution verified; original IDs retained | Implemented in Chapters 1–4 |',
'| Historical mixed-query sweep separated from safe-only utility slice; dual thresholds retained | Mapped in C1; wording review pending |':'| Mixed-query sweep separated from safe-only utility slice; retrieval/defense/generation thresholds distinguished | Implemented in Chapters 2–4 with empirical calibration figure |',
'| Safe/contrast slices mapped offline; no task-retention/answer-accuracy claim proposed | Mapped in C1; review pending |':'| Safe/contrast slices mapped offline; content availability and passage retention reported | Implemented in Chapters 1–4 and RQ5 |',
'| Saved results sliced by retained official type; correct false-positive denominators without rerun | C1 evidence documented; interpretation proposed |':'| Saved results sliced by retained official type; safe-query denominators used without rerun | Implemented in Chapters 1–4 |',
'| §§3.6–3.7 and accompanying appendix distinguish source traceability, analytical reproduction and execution reconstruction | Appendix drafted for review |':'| §§3.6–3.7 and accompanying appendix distinguish source traceability, analytical reproduction and execution reconstruction | Implemented; final submission layout pending |'
}
for old,new in replacements.items():master=master.replace(old,new)
start=master.index('## 7. Current next action'); end=master.index('## 8. Change log',start)
current='''## 7. Current next action

**Chapters 1–2 are complete as working drafts and ready for content review.** All C12-01–12 tasks are implemented. The [completion summary](artifacts/thesis_recovery/chapter_1_2_completion_v1/CHANGE_SUMMARY.md) records the chapter content, citation checks, figures and approved RQ refinement. The [task list](CHAPTER_1_2_COMPLETION_TASKS.md) and [validation](artifacts/thesis_recovery/chapter_1_2_completion_v1/validation.json) provide the implementation record.

Chapter 1 follows the supplied university structure: Background, Problem Definition and Scope, with aim/objectives, six questions, contributions and beneficiaries. Chapter 2 provides eight sections, 29 explanatory subsections, four comparison tables and two conceptual figures. The active master bibliography contains 52 checked primary-source references; a third conceptual figure appears in Chapter 1. Original snapshots and the old RQs remain preserved.

Chapters 3–4 remain ready for content review after completed EN-01–20 enrichment. This stage leaves Chapter 3 byte-identical and aligns only the Chapter 4 RQ1 interpretation paragraph and final question-answer section. The 2,354 static executions, 798 formal adaptive cases and 2,270-session descriptive baseline retain their established definitions; all 4,649 protected evidence-file hashes match. No evaluation reruns, model inference, fresh embeddings, judging or cloud jobs occurred.

**Next writing stage:** Chapter 5 Discussion, using the D22-approved questions, current Chapters 1–4, `DISCUSSION_HANDOFF.md`, decisions D19/D21 and the verified literature. Explain the empirical contribution through admission, reviewed behavior and completion, then discuss mechanism-appropriate future defenses and conceptual layering beyond D1+D2. Chapter 6 follows the settled Discussion. User content review and final Word/PDF preparation remain distinct from implementation completion. D3/D4 results stay outside the current empirical scope.

'''
master=master[:start]+current+master[end:]
entry='- v1.30 (2026-11-15): Completed C12-01–12. Rebuilt Chapters 1–2 under the supplied university section guidance, with approximately 2,950 and 7,420 words, 52 checked primary references, five tables across the two chapters and three compact conceptual diagrams. Implemented the user-approved six-theme RQ refinement (D22), aligned Chapter 4 reporting and the live map, and preserved all earlier wording. Checked source/claim coverage, references, links, figures, mirrors and 4,649 unchanged evidence hashes. Chapter 3 and empirical outcomes remain unchanged. Chapters 1–4 are ready for content review; Discussion is next.\n'
if '- v1.30 ' not in master:master+='\n'+entry
(V/'Thesis_Master_Plan.md').write_text(master);(P/'Thesis_Master_Plan.md').write_text(master)

readme='''# Chapters 1–2 completion package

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
'''
(P/'README.md').write_text(readme)
summary='''# Chapters 1–2 completion and review summary

The Introduction and Related Research are complete working chapters. They explain the research in detail, justify the implemented evaluation, and connect the approved questions to the completed Methods and Results.

| Output | Completed content |
|---|---|
| Chapter 1 | Approximately 2,950 words; the required Background, Problem Definition and Scope sections; 15 explanatory subsections; six objectives/questions; contribution table; one study-boundary figure |
| Chapter 2 | Approximately 7,420 words; eight main sections and 29 subsections; four source-linked comparison tables; two conceptual figures |
| Literature and references | 52 active primary-source records; 69 source-linked citation contexts; APA author–date citations; separate reference subsets and a checked master list |
| RQ alignment | User-approved six-theme refinement (D22); previous wording preserved; Chapter 4 answers and the live evidence map aligned |
| Living plan | Version 1.30; all C12-01–12 complete; Chapters 1–4 ready for content review; Chapter 5 is the next writing stage |

## Explanation and academic contribution

Chapter 1 develops the motivation from language-model applications through retrieval, agent interaction and indirect injection. It states the problem, aim, objectives and questions, then explains the empirical/methodological contribution and the beneficiaries of the work. The scope identifies what the testbed measures and how future defenses can be added.

Chapter 2 defines the terminology needed to read the thesis: parameters/context, instruction tuning, RLHF/DPO, RAG, passages, embeddings, cosine similarity, vector indexing, tools/APIs, ReAct, trust boundaries and attacker access. It reviews attack objectives, carrier preparation and bounded adaptation. Defense coverage includes lexical/normalization, semantic, spotlighting, structured-query, preference-training, detection/removal and action controls. Benchmark, utility, judging and uncertainty sections explain why the study keeps admission, reviewed outcomes and completion separate. Comparative tables relate prior methods and findings to this testbed rather than relying on headline-rate rankings.

The literature positioning recognizes existing agentic/adaptive research and identifies this study's specific value: connecting interpretable semantic/lexical decisions, document preparation, reviewed behavior, later searches and termination within an observable apparatus. Published family characteristics support model-selection context without being substituted for a controlled training-method experiment. Externally sourced wording is correctly attributed to adapted deepset data.

## Checks completed

- Matched Chapter 1/2 structure and reference approach to the supplied university guidance.
- Checked primary-source identities, publication/version status and the scope of cited claims; retained source locations and citation contexts.
- Confirmed all 52 active references are cited and all 14 Chapter 3 reference identities are covered.
- Checked all six questions against Chapter 1, the live map and Chapter 4's answer table.
- Inspected all three final diagrams; checked 600-dpi PNG and PDF/SVG exports, captions and local links.
- Reconciled the 2,354 fixed-payload executions and 798 formal adaptive cases quoted in the Introduction against established summaries.
- Verified all 4,649 protected evidence-file hashes. Chapter 3 remains byte-identical; Chapter 4 has reporting-only RQ alignment. Original sources and outcomes are preserved.
- Checked working copies and the versioned vault mirror. No evaluation was rerun.

## Next review and writing stage

Review Chapters 1–2 for emphasis and university/supervisor preferences, together with the already enriched Chapters 3–4. Then develop Chapter 5 around the approved six questions and the evidence-linked findings, followed by Chapter 6. Broader defenses and layered designs remain available for conceptual discussion and future empirical modules. Final Word/PDF typesetting, front matter and the short abstract follow the settled main text.
'''
(P/'CHANGE_SUMMARY.md').write_text(summary)

prior=P.parent/'chapter_3_4_enrichment_v1'
shutil.copy2(prior/'source_manifest.json',P/'source_manifest.json')
oldhash=json.loads((P/'input_snapshot_hashes.json').read_text())
hashfile=lambda path:hashlib.sha256(path.read_bytes()).hexdigest()
extra={f.name:hashfile(f) for f in (P/'inputs').iterdir() if f.is_file() and f.name not in oldhash}
(P/'additional_input_snapshot_hashes.json').write_text(json.dumps(extra,indent=2)+'\n')
completed={'status':'complete','date':'2026-11-15','master_plan_version':'1.30','tasks_completed':12,'chapters':validation['chapters'],'active_references':52,'source_linked_contexts':69,'conceptual_figures':3,'protected_evidence_files':4649,'user_decision':'D22: refine six existing themes to completed evidence','evaluations_rerun':False,'next_stage':'Chapter 5 Discussion after content review; Chapter 6 and final submission formatting follow.'}
(P/'completion.json').write_text(json.dumps(completed,ensure_ascii=False,indent=2)+'\n')
sync()
manifest={str(f.relative_to(P)):hashfile(f) for f in P.rglob('*') if f.is_file() and '__pycache__' not in f.parts and f.name not in ['artifact_manifest.json','validation.json']}
(P/'artifact_manifest.json').write_text(json.dumps(manifest,indent=2)+'\n');sync()
print(json.dumps({'status':'complete','tasks':12,'artifact_files':len(manifest),'extra_snapshots':len(extra),'master_plan':'1.30'}))
