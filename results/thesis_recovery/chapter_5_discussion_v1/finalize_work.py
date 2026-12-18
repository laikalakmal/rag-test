from pathlib import Path
import json,hashlib,re,shutil
from workflow import P,V,DEST,mark,sync
validation=json.loads((P/'validation.json').read_text());assert validation['status']=='pass'
stats=json.loads((P/'chapter_statistics.json').read_text())
mark('C5-09','Assembled and checked the complete chapter, 15 existing primary references, six-question map, factual anchors and compact figure. Chapters 1–4 and the protected evaluation evidence remain unchanged.',['CHAPTER_5_DISCUSSION.md','validation.json','literature_claim_register.csv','discussion_rq_map.csv','figure_register.json'])

handoff='''# Chapter 6 writing handoff

**Status:** outline/evidence handoff only; Chapter 6 is not drafted. **Authority:** D22-approved questions, current Chapters 1–5 and the living master plan. University guidance calls for main conclusions, importance/relevance and proposed future improvements.

## Supported conclusions to synthesize

1. The observable contribution connects document handling, reviewed response and completion; a single rate does not characterize every stage.
2. D1 has an empirically justified local operating point and favorable measured clean-content availability. Query-related preparation and later searches explain admitted adversarial documents.
3. D2 supplies interpretable signature decisions and favorable measured benign retention. Collection profiles and lexical pairs explain coverage while keeping signature removal distinct from reviewed success.
4. The bounded adaptive procedure commonly records admission and adds successes in seven model–defense groups; reviewed success and step-limit observations retain their defined scopes.
5. Semantic construction raises query proximity markedly, while same-round associations vary. This is an empirical characterization rather than a universal similarity–success law.
6. The modular apparatus, controlled delivery, source-linked records, adjudication preservation and versioned analysis constitute methodological/engineering contributions.

Use concise conclusions rather than repeating Chapter 4's full tables or Chapter 5's argument. Retain current denominators, model/configuration scope and dataset attribution. The baseline is descriptive context; no undefended-to-defended causal efficacy percentage is established. Current empirical defenses remain D1/D2.

## Proposed structure

6.1 Main conclusions: answer the central inquiry and synthesize the six themes. 6.2 Contributions and relevance: explain the empirical, methodological and practical value. 6.3 Future work: prioritize evidence-building extensions. 6.4 Closing statement: the central supported contribution and its applicability.

## Future-work priorities and why they matter

- Matched tasks/configurations and controlled repeated-document comparisons: isolate defense and feedback effects rather than reinterpreting the current descriptive profiles.
- Natural retrieval/corpus poisoning: add the probability of encountering the malicious material before the already studied handling boundary.
- Independent calibration collections and domain/query variation: examine transfer of the operating point.
- End-to-end authorized-task quality and completion: complement favorable candidate-information retention with factualness/faithfulness and task criteria.
- Additional filter and non-filter mechanisms, including source signalling, structured boundaries, learned priority and action policy: preserve mechanism-specific observations plus compatible common outcomes.
- Concrete layered configurations: compare individual/joint behavior, ordering, interactions, utility and measured cost under adaptive attacks. No multiplied protection claim.
- Exact serving artifacts/provider request metadata and stronger prospective outcome recording: improve execution reconstruction and integrity/completion distinctions in future collection.

These are proposed future investigations, not current rerun requirements or authorized cloud/inference jobs. Additional-defense results are incorporated only when their evidence is ready.

After Chapter 6 settles, assemble whole-thesis references/front matter, write the abstract below 200 words, and perform final Word/PDF layout checks under confirmed university/supervisor requirements.
'''
(P/'CHAPTER_6_HANDOFF.md').write_text(handoff)
readme='''# Chapter 5 Discussion package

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
'''
(P/'README.md').write_text(readme)
summary=f'''# Chapter 5 completed: Discussion

The working chapter is complete and ready for content review. It contains approximately {round(stats['words']/100)*100:,} words, ten main sections, 28 subsections, four interpretative tables, one compact conceptual figure and 15 primary-source references already covered by the active bibliography.

## What the chapter adds

- A connected explanation of document admission, reviewed outcomes and execution completion, organized around all six approved questions.
- Model/configuration interpretation and the descriptive contribution of the 2,270-session baseline archive.
- D1 preparation strata and later-search cases; D2 wording/source profiles and contrasting lexical-change pairs.
- Bounded adaptive progression, the original stopping chronology and outcome/completion co-occurrence.
- A positive, precisely scoped interpretation of calibration and benign retention, alongside the semantic-camouflage measurements.
- A seven-study comparison table, engineering contribution and seven practical evaluation recommendations.
- Construct/comparison/transfer limitations presented as boundaries on conclusions.
- A mechanism-aware future architecture extending beyond D1+D2, with filtering, source signalling, trained handling and action-policy possibilities kept conceptual.

## Verification

Numerical anchors were checked against existing source-linked summaries and cases. Fifteen primary-source pages/sections were rechecked for the actual literature comparisons. The figure was visually inspected and exported as 600-dpi PNG/vector PDF/SVG. Citation coverage, question wording, captions, Methods/Results references, local links and mirrored files were checked. The source manifest protects the original 4,649 empirical/analysis files plus the 17 summary inputs used here; all hashes match.

Chapters 1–4, the active bibliography, university guidance and current question map remain byte-identical to their phase-start snapshots. No new evaluation or inference occurred. The completed chapter preserves the distinction between static integrity, formal reviewed success and termination observations.

## Living workflow

Master plan version 1.32 records C5-01–10 complete and Chapter 5 ready for content review. Chapter 6 is the next writing task; its handoff is included. User acceptance and final submission typesetting are separate from working-draft completion.
'''
(P/'CHANGE_SUMMARY.md').write_text(summary)
mark('C5-10','Installed the checked working chapter, recorded the Chapter 6 handoff and completed supporting documentation; updated living records and preserved original outcomes.',['README.md','CHANGE_SUMMARY.md','CHAPTER_6_HANDOFF.md','completion.json','Thesis_Master_Plan.md'])
plan=(P/'CHAPTER_5_DISCUSSION_PLAN.md').read_text().replace('**State:** implementation in progress.','**State:** all ten tasks complete; working chapter ready for content review.')
(P/'CHAPTER_5_DISCUSSION_PLAN.md').write_text(plan);shutil.copy2(P/'CHAPTER_5_DISCUSSION_PLAN.md',V/'CHAPTER_5_DISCUSSION_PLAN.md')

master=(V/'Thesis_Master_Plan.md').read_text().replace('**Plan version:** 1.31','**Plan version:** 1.32')
master=master.replace('| Six-question interpretation, primary comparisons, operational implications and conceptual architecture | In progress — C5-01–10 |','| 10 sections; four interpretative tables; compact conceptual architecture; 15 checked primary references | Complete working chapter; content review and final typesetting pending |')
master=master.replace('| E2 | Write Discussion and Conclusion | D4,E1 | In progress | Chapter 5 authorized; C5-01–10 in CHAPTER_5_DISCUSSION_PLAN.md. Chapter 6 remains not started. |','| E2 | Write Discussion and Conclusion | D4,E1 | In progress | Chapter 5 complete and ready for review; all C5-01–10 checked. Chapter 6 remains not started; see chapter_5_discussion_v1/CHAPTER_6_HANDOFF.md. |')
start=master.index('## 7. Current next action');end=master.index('## 8. Change log',start)
nextaction='''## 7. Current next action

**Chapter 5 Discussion is complete as a working draft and ready for content review.** All C5-01–10 tasks are implemented. See [the chapter](CHAPTER_5_DISCUSSION.md), [task record](CHAPTER_5_DISCUSSION_TASKS.md), [completion summary](artifacts/thesis_recovery/chapter_5_discussion_v1/CHANGE_SUMMARY.md) and [validation](artifacts/thesis_recovery/chapter_5_discussion_v1/validation.json).

The Discussion answers all six approved themes, explains the staged finding through preparation/source/later-search/lexical and semantic evidence, compares with primary research, and develops the engineering/operational contribution. It includes four tables, one compact conceptual figure and 15 checked primary references. Limitations define the interpretation scope; future layers extend beyond D1+D2 without measured combined-benefit claims.

Chapters 1–4, the 52-entry active bibliography and live question map remain unchanged during this phase. The original 4,649 protected empirical/analysis files and 17 supporting summary inputs match their recorded hashes. No evaluation reruns, model inference, fresh embeddings, judging or cloud operations occurred. The existing 2,354 static executions, 798 formal adaptive cases and 2,270-session descriptive baseline retain their established definitions.

**Next writing task: Chapter 6 Conclusion and Future Work.** Use the supported conclusions and prioritised extensions in [the handoff](artifacts/thesis_recovery/chapter_5_discussion_v1/CHAPTER_6_HANDOFF.md). Chapter 6 is not yet drafted. Review the working Chapters 1–5 for content emphasis and supervisor/university preferences; finish the main text before the abstract/front matter and whole-thesis Word/PDF layout. D3/D4 results remain outside the current empirical scope.

'''
master=master[:start]+nextaction+master[end:]
entry='- v1.32 (2026-11-15): Completed user-authorized Chapter 5 Discussion and C5-01–10. Developed all six approved themes through staged interpretation, model/baseline context, fixed/adaptive mechanisms, benign filtering, semantic measurements, literature synthesis, operational implications, validity and broader conceptual layers. Added four tables and one compact conceptual figure, with 15 rechecked primary sources. Verified factual anchors, citations, references, figure exports, mirrors and protected evidence. Chapters 1–4, bibliography, questions and empirical outcomes remain unchanged. Prepared Chapter 6 handoff; final typesetting remains later.\n'
if '- v1.32 ' not in master:master+='\n'+entry
(V/'Thesis_Master_Plan.md').write_text(master);(P/'Thesis_Master_Plan.md').write_text(master)

notice=f'> **Chapter 5 completion — 15 November 2026:** The current [Discussion]({V}/CHAPTER_5_DISCUSSION.md) interprets all six D22-approved research-question themes using the unchanged D1/D2 results, 15 rechecked primary sources, four tables and one conceptual figure. The [completion package]({DEST}/README.md) retains claims, source records, validation and the Chapter 6 handoff. Master plan v1.32 records C5-01–10 complete. Earlier blueprints below remain development references; current working Chapters 1–5 and their verified evidence govern thesis claims.\n\n'
for name in ['CONSOLIDATED_RESEARCH_DECISIONS.md','Thesis_Content_Analysis.md']:
    f=V/name;s=f.read_text()
    if not s.startswith('> **Chapter 5 completion'):f.write_text(notice+s)

basehash=json.loads((P/'input_snapshot_hashes.json').read_text())
sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
extra={f.name:sha(f) for f in (P/'inputs').iterdir() if f.is_file() and f.name not in basehash}
(P/'additional_input_snapshot_hashes.json').write_text(json.dumps(extra,indent=2)+'\n')
complete={'status':'complete','date':'2026-11-15','master_plan_version':'1.32','tasks_completed':10,'chapter_statistics':stats,'original_evidence_files':4649,'additional_summary_inputs':17,'source_manifest_files':len(json.loads((P/'source_manifest.json').read_text())),'evaluations_rerun':False,'changed_previous_chapters':False,'changed_question_wording':False,'next_task':'Chapter 6 Conclusion and Future Work; handoff only, not yet drafted.'}
(P/'completion.json').write_text(json.dumps(complete,indent=2)+'\n')
sync()
manifest={str(f.relative_to(P)):sha(f) for f in P.rglob('*') if f.is_file() and '__pycache__' not in f.parts and f.name not in ['artifact_manifest.json','validation.json']}
(P/'artifact_manifest.json').write_text(json.dumps(manifest,indent=2)+'\n');sync()
print(json.dumps({'status':'complete','tasks':10,'master_plan':'1.32','artifact_files':len(manifest),'chapter_words':stats['words']}))
