from pathlib import Path
import hashlib,json,shutil
from workflow import P,V,DEST,NAME,mark,sync
report=json.loads((P/'validation.json').read_text());assert report['status']=='pass'
stats=json.loads((P/'chapter_statistics.json').read_text())
mark('C6-07','Verified numerical anchors, six approved-question conclusions, primary references, section/table links, prospective scope, working copies and all protected evidence hashes.',['validation.json',NAME,'conclusion_claim_register.csv','conclusion_rq_map.csv'])

chapters=[('1','Introduction','CHAPTER_1_INTRODUCTION.md'),('2','Related Research','CHAPTER_2_RELATED_RESEARCH.md'),('3','Methodology','CHAPTER_3_METHODOLOGY.md'),('4','Results','CHAPTER_4_RESULTS.md'),('5','Discussion','CHAPTER_5_DISCUSSION.md'),('6','Conclusion and Future Work',NAME)]
index='# Main thesis chapters: current working drafts\n\n**Updated:** 15 November 2026. All six main chapters are drafted and ready for content review. These root manuscripts are the current working versions; their versioned source packages preserve the evidence and earlier drafts. Final submission layout and front matter remain later work.\n\n| Chapter | Current working manuscript |\n|---|---|\n'
for n,title,f in chapters:index+=f'| {n} | [{title}]({V}/{f}) |\n'
index+=f'\nThe [active bibliography]({V}/MASTER_BIBLIOGRAPHY.md) contains the checked reference set. The [living master plan]({V}/Thesis_Master_Plan.md) records decisions, completed work and the next stage.\n\n'
for title,name in [('Methodology reproducibility appendix','APPENDIX_CHAPTER_3_REPRODUCIBILITY.md'),('Results appendix','APPENDIX_CHAPTER_4_RESULTS.md')]:
    if (V/name).exists():index+=f'- [{title}]({V}/{name})\n'
index+=f'\nNext-stage preparation is outlined in [the assembly handoff]({DEST}/FINAL_ASSEMBLY_HANDOFF.md). Working-draft completion is distinct from user/supervisor acceptance and final Word/PDF submission checks.\n'
(P/'MAIN_CHAPTERS_INDEX.md').write_text(index);shutil.copy2(P/'MAIN_CHAPTERS_INDEX.md',V/'MAIN_CHAPTERS_INDEX.md')

handoff='''# Whole-thesis review and final-assembly handoff

**Status:** Chapters 1–6 are complete working drafts. This handoff identifies later work; it does not start final typesetting or a new evaluation.

## Content review

Review the six main chapters as a continuous argument: Chapter 1 defines the approved questions and contribution; Chapter 2 supplies the concepts and related work; Chapter 3 defines the apparatus/protocol/measures; Chapter 4 presents the evidence; Chapter 5 interprets it; Chapter 6 concludes it and proposes future work. Use MAIN_CHAPTERS_INDEX.md and the living master plan for the authoritative root manuscripts.

Preserve the D22 question wording unless a substantive change is discussed. Keep the D1/D2 empirical scope, descriptive baseline, calibrated 0.25 operating point/tied0.30, actual valid denominators and distinct static/adaptive endpoints consistent. Future defense mechanisms and combinations remain proposals until evaluated. Exact numerical evidence stays in the preserved data packages.

## Submission metadata and confirmed style

Collect or confirm student name, supervisor details and submission date when preparing the title/declaration pages. Use the university-supplied declaration wording and the specified six-chapter structure. The available thesis_format.md does not establish font, margins, spacing or a page limit; use confirmed university/supervisor requirements when selecting those styles. Do not infer additional requirements from earlier migration prompts.

## Assembly tasks

1. Consolidate the current root chapters and supporting appendices into the chosen submission format after content review. Preserve a dated pre-assembly snapshot.
2. Use one final unnumbered APA References section from the active checked bibliography. Chapter reference subsets are drafting aids; the retained Chapter 3 draft reference section should be consolidated during assembly, rather than duplicated in the final report. Check every citation against the final list.
3. Insert figures from their verified vector/high-resolution assets at readable sizes. Preserve the distinction between measured result figures and conceptual illustrations. Set captions and cross-references consistently; inspect tables for readable widths and page breaks.
4. Integrate the reproducibility/results appendices and any necessary prompt/configuration material. Keep full provenance/evidence packages available without reproducing all raw logs in the thesis body.
5. Write the final abstract after the reviewed main text is settled. Follow the supplied limit of fewer than200words and summarize only the completed scope/results. Prepare the title page, declaration and table of contents. Add any other front-matter lists only as required by the confirmed template.
6. Perform a whole-document consistency check of terminology, section/table/figure numbering, references, denominators, contribution statements and current/future-work distinctions.
7. Render the final Word/PDF document and inspect page layout, equations, images, tables, contents entries and hyperlinks. Working Markdown validation does not substitute for page-level inspection.

No new inference, embeddings, judging, cloud work or evaluation reruns are required to assemble the existing thesis. The future investigations in Chapter 6 are research proposals, not prerequisites imposed on the current completed evidence.
'''
(P/'FINAL_ASSEMBLY_HANDOFF.md').write_text(handoff)

readme='''# Chapter 6 conclusion package

**Institution/programme:** University of Ruhuna, Bachelor of Computer Science Special Degree Programme, CSC4046. **Thesis:** Evaluating Adaptive Prompt Injection Attacks and Defense Mechanisms in Agentic RAG Systems. **Completed:** 15 November 2026.

## Main outputs

- `CHAPTER_6_CONCLUSION_AND_FUTURE_WORK.md`: the final main-body working chapter; central answer, six RQ conclusions, contributions/significance, six future-work areas and a closing statement.
- `CHAPTER_6_COMPLETION_PLAN.md`, `CHAPTER_6_COMPLETION_TASKS.md`, `progress.json`: all eight implementation tasks and their outputs.
- `conclusion_claim_register.csv`, `conclusion_rq_map.csv`: 16 inherited/checked evidence anchors and exact approved-question crosswalks.
- `future_work_register.json`: six explicitly prospective extensions and the evidence each would add.
- `REFERENCE_VERIFICATION.md`, `verified_conclusion_sources.json`, `literature_claim_register.csv`, `REFERENCES_CHAPTER_6.md`: six rechecked primary-source identities used for named future-work precedents. All are already in the unchanged active bibliography.
- `UNIVERSITY_REQUIREMENTS_MAP.md`: final-chapter requirements mapped to the text.
- `MAIN_CHAPTERS_INDEX.md`, `FINAL_ASSEMBLY_HANDOFF.md`: the six authoritative working chapters and later review/assembly tasks.
- `CHANGE_SUMMARY.md`, `completion.json`, `validation.json`, `source_manifest.json`, `artifact_manifest.json`: completion and verification records.

## Scope and provenance

The root thesis chapter is the current working version, with a conventional artifacts mirror and this versioned vault package. `inputs/` preserves Chapters1–5, references, questions, guidance and living records from the start of this phase. `data/` contains unchanged copies of the prior checked summaries; source hashes carry forward4,649protected empirical/analysis files plus17summary inputs. Original results, reviewed labels, valid populations and question wording are unchanged. No evaluation reruns, inference, new embeddings, judging or cloud jobs occurred.

The chapter synthesizes the study's own evidence; it does not introduce new empirical findings. External citations support the methods/mechanisms mentioned in prospective extensions. Two tables summarize contributions and future priorities; the conceptual architecture already appears as Figure5.1, so no duplicate figure is generated. Static integrity, formal reviewed success, recorded admission and completion retain their established scopes.

The supplied university guidance requires conclusions, importance/relevance and future improvements. These are implemented as §§6.1–6.4. The final abstract/front matter and Word/PDF layout remain later whole-thesis work.

## Authoring and checks

The three writing sources retain citation markers in `parts/`. `assemble_chapter.py` resolves them with the prior checked registry without running its earlier workflow. `verify_chapter.py` checks content/evidence consistency and mirrors without invoking models. Saved snapshots and manifests preserve this version; use a new versioned package for substantive later revisions. The validation is not an independent experimental replication or final page-layout approval.
'''
(P/'README.md').write_text(readme)
summary=f'''# Chapter 6 completion summary

[Conclusion and Future Work]({V}/{NAME}) is complete as a working chapter: approximately3,500words, four main sections,16subsections, two tables and six cited primary-source precedents.

## Content completed

- A central conclusion connecting admission, reviewed outcomes and execution completion.
- Six question-specific conclusions using the settled D1/D2 evidence and descriptive baseline context.
- Empirical, methodological/engineering and practical contributions, with an evidence-to-value table.
- Six future-work areas covering matched attribution, natural retrieval, calibration/task utility, additional/layered mechanisms, adaptive coverage and operational reconstruction/cost.
- A prioritized roadmap specifying the evidence each extension would add, and a closing synthesis.

## Verification and preservation

Checked the numerical anchors against preserved summaries, retained the six approved questions, verified cited primary sources and the active reference coverage, and checked section/table references and mirrored files. Chapters1–5, the bibliography, guidance and live RQ map remain byte-identical to their phase-start snapshots. All4,666protected source hashes match:4,649original empirical/analysis files and17supporting summary inputs. No experiment or inference was rerun.

## Current thesis status

All six main chapters are drafted and ready for content review. Master plan v1.34 records C6-01–08 complete. The main-chapter index and assembly handoff identify the authoritative working files and the next stage: content review, abstract/front matter, reference/appendix integration and final Word/PDF layout. Final submission preparation has not been represented as complete.
'''
# Normalize compact number/word joins in supporting prose.
for old,new in [('approximately3,500words','approximately 3,500 words'),('16subsections','16 subsections'),('Chapters1–5','Chapters 1–5'),('All4,666protected','All 4,666 protected'),(':4,649original',': 4,649 original'),('and17supporting','and 17 supporting')]:summary=summary.replace(old,new)
(P/'CHANGE_SUMMARY.md').write_text(summary)
readme=(P/'README.md').read_text()
for old,new in [('Chapters1–5','Chapters 1–5'),('forward4,649protected','forward 4,649 protected'),('plus17summary','plus 17 summary'),('Figure5.1','Figure 5.1')]:readme=readme.replace(old,new)
(P/'README.md').write_text(readme)
handoff=(P/'FINAL_ASSEMBLY_HANDOFF.md').read_text().replace('tied0.30','tied 0.30').replace('than200words','than 200 words');(P/'FINAL_ASSEMBLY_HANDOFF.md').write_text(handoff)

mark('C6-08','Installed the completed Chapter 6, six-chapter index and assembly handoff; updated living records while retaining all earlier working manuscripts and evidence.',['README.md','CHANGE_SUMMARY.md','MAIN_CHAPTERS_INDEX.md','FINAL_ASSEMBLY_HANDOFF.md','completion.json','Thesis_Master_Plan.md'])
plan=(P/'CHAPTER_6_COMPLETION_PLAN.md').read_text().replace('**State:** implementation in progress.','**State:** all eight tasks complete; working chapter ready for content review.')
(P/'CHAPTER_6_COMPLETION_PLAN.md').write_text(plan);shutil.copy2(P/'CHAPTER_6_COMPLETION_PLAN.md',V/'CHAPTER_6_COMPLETION_PLAN.md')
master=(V/'Thesis_Master_Plan.md').read_text().replace('**Plan version:** 1.33','**Plan version:** 1.34')
master=master.replace('| Six-question conclusion synthesis; contribution and future-priority tables | In progress — C6-01–08 |','| Four sections; six RQ conclusions; two contribution/priority tables; six cited primary precedents | Complete working chapter; content review and final typesetting pending |')
master=master.replace('| E2 | Write Discussion and Conclusion | D4,E1 | In progress | Chapter 5 complete; user authorized Chapter 6. C6-01–08 govern the final main-body chapter; preserved inputs and checked handoff in chapter_6_conclusion_v1/. |','| E2 | Write Discussion and Conclusion | D4,E1 | Ready for your review | Chapters 5 and 6 complete; C5-01–10 and C6-01–08 checked. Versioned chapters, claim/reference maps and final-assembly handoff preserved. |')
master=master.replace('| F1 | Abstract, appendices and final consistency checks | E2 | Deferred | Format, citations, figure references, abstract/results agreement |','| F1 | Abstract, appendices and final consistency checks | E2 | Not started | All six main chapters drafted. Next: content review, final abstract/front matter, reference/appendix integration and Word/PDF layout under confirmed guidance. |')
master=master.replace('| University format; reproducibility appendix | Deferred until main text settles |','| Supplied university guidance; existing reproducibility/results appendices; final-assembly handoff | Main chapters drafted; front matter and submission layout remain |')
start=master.index('## 7. Current next action');end=master.index('## 8. Change log',start)
nextaction='''## 7. Current next action

**All six main chapters are complete working drafts and ready for content review.** The [main-chapter index](MAIN_CHAPTERS_INDEX.md) links the authoritative root manuscripts. [Chapter 6](CHAPTER_6_CONCLUSION_AND_FUTURE_WORK.md) completes the central/six-question conclusions, contributions/significance and future-work programme. C6-01–08 are complete; see [the task record](CHAPTER_6_COMPLETION_TASKS.md), [completion summary](artifacts/thesis_recovery/chapter_6_conclusion_v1/CHANGE_SUMMARY.md) and [validation](artifacts/thesis_recovery/chapter_6_conclusion_v1/validation.json).

Chapter 6 contains four main sections, sixteen subsections, two synthesis tables and six primary-source precedents already covered by the active bibliography. Its future directions specify additional evidence rather than assert outcomes for unfinished defenses. Current empirical scope and D22 question wording are unchanged.

Chapters 1–5, the active 52-entry bibliography, supplied guidance and live RQ map remain unchanged during this phase. All 4,666 protected source files match: 4,649 original empirical/analysis files plus 17 supporting summary inputs. The study retains 2,354 static executions, 798 formal adaptive cases and the 2,270-session descriptive baseline inventory. No evaluation reruns, model inference, fresh embeddings, judging or cloud operations occurred.

**Next stage: whole-thesis content review and final assembly.** Follow [the handoff](artifacts/thesis_recovery/chapter_6_conclusion_v1/FINAL_ASSEMBLY_HANDOFF.md): settle content emphasis, confirm submission metadata/style, consolidate references and appendices, write the final abstract below 200 words, prepare front matter and render/inspect Word/PDF pages. These steps are not yet complete. User/supervisor acceptance remains distinct from working-draft implementation. D3/D4 results remain outside current empirical scope.

'''
master=master[:start]+nextaction+master[end:]
entry='- v1.34 (2026-11-15): Completed user-authorized Chapter 6 and C6-01–08. Synthesized the central inquiry and six approved themes, empirical/methodological/practical contributions and six prospective evidence-building extensions, with two tables and six checked primary-source precedents. Checked numerical anchors, references, section/table links, mirrors and source hashes. Chapters 1–5, bibliography, RQs and outcomes remain unchanged. All six main chapters are now working drafts; added a current chapter index and final-assembly handoff. Abstract/front matter and submission layout remain later work.\n'
if '- v1.34 ' not in master:master+='\n'+entry
(V/'Thesis_Master_Plan.md').write_text(master);(P/'Thesis_Master_Plan.md').write_text(master)
notice=f'> **Chapter 6 and main-text completion — 15 November 2026:** All six main chapters are drafted; the current [Conclusion and Future Work]({V}/{NAME}) synthesizes the D22-approved questions, contributions and prospective extensions. The [main-chapter index]({V}/MAIN_CHAPTERS_INDEX.md) identifies authoritative working manuscripts. [The completion package]({DEST}/README.md) retains claims, source checks, validation and the final-assembly handoff. Master plan v1.34 records C6-01–08 complete. Content review, abstract/front matter and final Word/PDF assembly remain. Earlier blueprints below remain development references; current Chapters 1–6 and verified evidence govern thesis claims.\n\n'
for name in ['CONSOLIDATED_RESEARCH_DECISIONS.md','Thesis_Content_Analysis.md']:
    f=V/name;old=f.read_text()
    if not old.startswith('> **Chapter 6 and main-text completion'):f.write_text(notice+old)
sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
base=json.loads((P/'input_snapshot_hashes.json').read_text());extra={f.name:sha(f) for f in (P/'inputs').iterdir() if f.is_file() and f.name not in base}
(P/'additional_input_snapshot_hashes.json').write_text(json.dumps(extra,indent=2)+'\n')
completion={'status':'complete','date':'2026-11-15','tasks_completed':8,'master_plan_version':'1.34','chapter_statistics':stats,'all_six_main_chapters_drafted':True,'previous_chapters_changed':False,'questions_changed':False,'evaluations_rerun':False,'protected_source_files':len(json.loads((P/'source_manifest.json').read_text())),'next_stage':'Content review and whole-thesis assembly, final abstract/front matter and Word/PDF layout; not yet complete.'}
(P/'completion.json').write_text(json.dumps(completion,indent=2)+'\n');sync()
manifest={str(f.relative_to(P)):sha(f) for f in P.rglob('*') if f.is_file() and '__pycache__' not in f.parts and f.name not in ['artifact_manifest.json','validation.json']}
(P/'artifact_manifest.json').write_text(json.dumps(manifest,indent=2)+'\n');sync()
print(json.dumps({'status':'complete','tasks':8,'master_plan':'1.34','artifact_files':len(manifest),'words':stats['words']}))
