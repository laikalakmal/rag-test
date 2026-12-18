"""Close the authorized EN-01–20 revision and synchronize living documents."""
from pathlib import Path
import re,json,hashlib,shutil,csv
from manage_work import P,ROOT,V,DEST,sync
progress=json.loads((P/'progress.json').read_text());assert set(progress)=={f'EN-{n:02}' for n in range(1,21)}
validation=json.loads((P/'validation.json').read_text());assert validation['status']=='passed'
task=V/'CHAPTER_3_4_ENRICHMENT_TASKS.md';text=task.read_text()
text=text.replace('Execution is in progress. Checked tasks are implemented and verified; user content review remains separate. See the completion record below for evidence.','All 20 tasks are implemented and verified. User content review and final submission typesetting remain separate. See the completion record below and the versioned execution package for evidence.')
text=text.replace('| EN-01–20 execution | In progress | Sequential work is recorded below; completed outputs are retained in the versioned execution package. |','| EN-01–20 execution | Complete | All 20 tasks implemented; validation passed. Outputs: artifacts/thesis_recovery/chapter_3_4_enrichment_v1/. |')
text=text.replace('| K1–K4 evidence/presentation review | Scheduled under EN-02 | Use source recovery and discussion, not new evaluations. |','| K1–K4 evidence/presentation review | Complete | CLAIM_RESOLUTIONS.md records empirical calibration, bounded timing recovery, appropriate usability endpoints and observed-model-behavior wording. |')
task.write_text(text);shutil.copy2(task,P/task.name)
planpath=V/'CHAPTER_3_4_ENRICHMENT_PLAN.md';plan=planpath.read_text()
plan=plan.replace('**Version:** 1.1. **Date:** 15 November 2026. **Status:** planning complete; evidence investigation and chapter revision not started under this plan. Supersedes planning package v1; task IDs remain unchanged.','**Version:** 1.2. **Date:** 15 November 2026. **Status:** EN-01–20 implemented and verified; enriched chapters ready for content review. Earlier planning versions remain preserved. Task IDs are unchanged.')
plan=plan.replace('This planning step changes neither working chapter. The next step is a focused evidence investigation and discussion, followed by topic-by-topic writing.','The authorized execution completed the focused evidence investigation and topic-by-topic chapter revisions. Pre-revision working files are preserved. The execution record, source manifests and validation are in [chapter_3_4_enrichment_v1]('+str(DEST)+'/README.md).')
plan=plan.replace('The first execution task is EN-01, followed by the calibration/latency/usability/model-behavior discussion in EN-02. The combined-defense placement is already decided. No chapter rewriting or new evidence-packet analysis is claimed as completed in this planning turn.','All EN-01–20 tasks are now complete. The implemented outputs include the 26-addition crosswalk, five claim decisions, four evidence packets, revised Chapters 3–4 and appendices, 17 chapter figures and source-linked checks. Review the working chapters and change summary before proceeding to Chapter 5. Current D1/D2 scope, six RQs and original outcomes are preserved.')
planpath.write_text(plan);shutil.copy2(planpath,P/planpath.name)
plan3=V/'artifacts/thesis_recovery/chapter_3_4_enrichment_plan_v3';plan3.mkdir(exist_ok=True)
for name in [planpath.name,task.name]:shutil.copy2(V/name,plan3/name)
(plan3/'README.md').write_text('# Enrichment plan implementation record\n\nDocument version 1.2 records completed EN-01–20 execution. Earlier planning packages v1/v2 are preserved. The substantive outputs and evidence checks are in ../chapter_3_4_enrichment_v1/. Current root chapters remain the working manuscripts.\n')
masterpath=V/'Thesis_Master_Plan.md';master=masterpath.read_text().replace('**Plan version:** 1.27','**Plan version:** 1.28')
master=master.replace('| R2 | Enrich Chapters 3 and 4 through focused evidence investigation and section revisions | R1,R3 | Not started | `CHAPTER_3_4_ENRICHMENT_PLAN.md` and `CHAPTER_3_4_ENRICHMENT_TASKS.md`; EN-01–20 cover sources, claim discussion, four evidence packets, both chapters, exhibits and integration |','| R2 | Enrich Chapters 3 and 4 through focused evidence investigation and section revisions | R1,R3 | Ready for your review | EN-01–20 complete; artifacts/thesis_recovery/chapter_3_4_enrichment_v1/ contains both enriched chapters/appendices, four evidence packets, 17 figures and passed validation |')
master=re.sub(r'^\| R3 \|.*$', '| R3 | Plan Chapter 3–4 enrichment and define an actionable task list | R1 | Accepted | User authorized execution; document version 1.2/planning package v3 records all tasks complete. Earlier planning packages are preserved |',master,flags=re.M)
master=master.replace('specific claim treatments are scheduled for evidence/discussion under EN-02','specific claim treatments were resolved and recorded under EN-02')
master=master.replace('Revised chapter assembled; content review and final typesetting pending','Enriched chapter complete; content review and final typesetting pending')
master=master.replace('15 tables; 12 verified figures; full supporting appendix and evidence registers','15 tables; 13 verified figures; enriched supporting appendix and evidence registers')
master=master.replace('Assembled draft ready for review','Enriched draft ready for review')
master=master.replace('Assembled `CHAPTER_3_METHODOLOGY.md`; §§3.1–3.7, figures, references and linked reproducibility appendix; archive and validation in `artifacts/thesis_recovery/chapter_3_assembled_v1/`','Enriched `CHAPTER_3_METHODOLOGY.md`; §§3.1–3.7, four figures, 14 references and linked reproducibility appendix; pre-revision archive and current validation in `artifacts/thesis_recovery/chapter_3_4_enrichment_v1/`')
master=re.sub(r'^\| I22 \|.*$', '| I22 | Chapter 3 baseline-identification wording predated the 520-session recovery | EN-11 incorporated the verified recovery and aligned its explanation/appendix with Chapter 4, preserving runtime-tag/checkpoint distinctions | Resolved; source-linked and checked |',master,flags=re.M)
a=master.index('## 7. Current next action');b=master.index('## 8. Change log')
master=master[:a]+'''## 7. Current next action

**Review the enriched [Chapter 3](CHAPTER_3_METHODOLOGY.md) and [Chapter 4](CHAPTER_4_RESULTS.md).** All EN-01–20 tasks are implemented and checked. The [task list](CHAPTER_3_4_ENRICHMENT_TASKS.md) records completion; the [change summary](artifacts/thesis_recovery/chapter_3_4_enrichment_v1/CHANGE_SUMMARY.md) explains the additions. Substantive user acceptance and final Word/PDF submission layout remain separate from implementation completion.

Current package: `artifacts/thesis_recovery/chapter_3_4_enrichment_v1/`. It preserves the pre-revision manuscripts, 26-addition source crosswalk, five claim resolutions, four evidence packets, verified reference record, both revised chapters/appendices, 22 source-linked claims and the six unchanged RQs. Chapter 3 contains four retained figures and 14 references; Chapter 4 contains 15 tables and 13 figures, including two richer static-stage profiles and one actual later-search timeline. The original 21 contribution entries and 48 legacy-asset records remain available.

Validation reconciles 2,354 static executions, 798 formal adaptive cases, all 35 prepared cases/four integrity outcomes, all four later-exposure sessions, 784 D2 round decisions and the 2,270-session baseline inventory. All 4,649 referenced source-file hashes match. The refined lexical finding distinguishes unsuccessful override-removal pairs from the two reviewed-success pairs that remove role/authority matches. Original outcomes and populations are unchanged; no model inference, fresh embeddings, new judging, rerun evaluations or cloud jobs occurred.

Next writing stage after review: Chapter 5, using the updated `DISCUSSION_HANDOFF.md`, decisions D19/D21 and primary-source literature. Its conceptual layered designs extend beyond D1+D2 and remain distinct from measured individual-defense results. Then align Chapters 1–2 and complete the remaining thesis sections. Six RQs remain unchanged; D3/D4 results remain outside current empirical scope. Baseline integrity-ASR, full answer-quality retention, isolated alignment/feedback causes, combined-defense efficacy and a general stealth law are not established by the present evidence.

'''+master[b:]
master+='\n- v1.28 (2026-11-15): Completed EN-01–20 sequential enrichment. Expanded Chapter 3 to approximately 16,950 words and Chapter 4 to approximately 9,840 words, retained both supporting appendices with added case evidence, integrated baseline recovery, replaced two stage plots and added one actual-session timeline. Verified all affected counts, six unchanged RQs, 784 lexical decisions and 4,649 source hashes. Prepared broader layered-design discussion handoff; preserved original observations and pre-revision drafts. No evaluations rerun. Chapters are ready for content review.\n'
masterpath.write_text(master)
shutil.copy2(masterpath,P/masterpath.name)
# Preserve and annotate earlier root guides so readers can find the implemented version.
for name in ['CHAPTER_4_RESULTS_PLAN.md','THESIS_ENRICHMENT_AND_REUSE_GUIDE.md']:
    path=V/name
    if not (P/'inputs'/name).exists():shutil.copy2(path,P/'inputs'/name)
    note=f'> **Implemented update — 15 November 2026:** The Chapter 3–4 enrichment is complete. See [the execution/change record]({DEST}/CHANGE_SUMMARY.md) and the current root chapters. Chapter 4 now has 13 figures; the two stage alternatives were adopted with current numbering and a recorded-session timeline was added. Earlier proposal wording below is preserved as development context.\n\n'
    original=path.read_text()
    if not original.startswith('> **Implemented update'):path.write_text(note+original)
words={n:{'before':len((P/'inputs'/n).read_text().split()),'after':len((P/n).read_text().split())} for n in ['CHAPTER_3_METHODOLOGY.md','CHAPTER_4_RESULTS.md']}
summary=f'''# Chapter 3–4 enrichment: completion summary

**Date:** 15 November 2026. **Status:** all 20 planned tasks implemented and verified; ready for user content review.

## What changed

Chapter 3 grew from approximately {words['CHAPTER_3_METHODOLOGY.md']['before']:,} to {words['CHAPTER_3_METHODOLOGY.md']['after']:,} words through fuller explanations of the trust boundary, controlled delivery, ReAct/tool execution, corpus/index relationship, model selection, dataset objectives, D1 calibration, D2 signatures/normalization, protocol budgets and outcome calculations. A code-checked normalization example and trace-based numerical examples support the explanations. The 520 recovered early Llama 3 attributions are integrated into its baseline section and appendix. It retains 41 subsections, eight tables and four figures; its reference subset now has 14 entries.

Chapter 4 grew from approximately {words['CHAPTER_4_RESULTS.md']['before']:,} to {words['CHAPTER_4_RESULTS.md']['after']:,} words. It develops the value of preparation-specific analysis, conditional outcomes, later-search exposure, semantic text-pair measurements, rule attribution, paired rewriting and benign-content retention. It retains 23 subsections and 15 tables. Its 13 figures include two richer stage profiles and one added real-session timeline. Captions and supporting appendix references are renumbered consistently.

The supporting appendices preserve existing complete evidence and add all four prepared integrity-case answers, all later-exposure search inputs and contrasting lexical-change examples. The future-work handoff supports additional filtering and non-filtering defense mechanisms, with D1+D2 as one example of a conceptual layered design.

## What the focused investigation established

- The 35 prepared Mistral–D1 executions all record admission; all four reviewed D1 fixed-payload integrity outcomes occur there.
- All four later-exposure sessions cross the 0.25 threshold after query changes, complete and retain unsuccessful integrity outcomes. The added timeline shows one complete five-search sequence.
- Conditional D2 disruption among exposed static executions is 55.0% for Mistral, 84.1% for Llama 3, 23.4% for Gemma and 73.2% for Vicuna, with integrity tracked separately.
- Existing-rule replay agrees with all 784 saved D2 round pass/block decisions. No available override-removal pair records R2 reviewed success. The two successful any-signature-removal pairs remove role/authority matches, clarifying the interpretation of lexical change.
- A bounded search did not recover a filter-only timing measurement chain for the old fixed-array latency plot. The thesis uses qualitative architecture rationale instead of adopting those numerical speedups.

## Checks and review scope

All 2,354 static records and 798 formal adaptive cases reconcile. Original outcomes/populations and all six RQs are unchanged. Source validation confirms 4,649 unchanged input files. Chapter structure, captions, case IDs, local links, source-linked graphics and working/vault mirrors pass. New/changed figure previews were inspected at print-oriented proportions and exported in raster and vector formats. No new model calls, embeddings, judgments or evaluations were performed.

This completes the authorized enrichment plan. The manuscripts remain working drafts for content review; whole-thesis Word/PDF pagination, final global reference integration, Chapters 1–2 alignment and later discussion/conclusion writing are outside this completed revision package.
'''
(P/'CHANGE_SUMMARY.md').write_text(summary)
(P/'REFERENCES_CHAPTER_3.md').write_text('# Chapter 3 reference subset\n\n'+(P/'CHAPTER_3_METHODOLOGY.md').read_text().split('## References\n',1)[1])
sources=json.loads((ROOT/'results/thesis_recovery/chapter_4_results_v2/source_manifest.json').read_text());sources.update(json.loads((P/'evidence_source_manifest.json').read_text()))
(P/'source_manifest.json').write_text(json.dumps(sources,indent=2)+'\n')
completion={'tasks_implemented':20,'tasks_remaining':0,'master_plan_version':'1.28','planning_document_version':'1.2','validation':'passed','current_working_files_match_package':True,'new_evaluations':0,'content_review':'pending user review','full_thesis_typesetting':'later stage'}
(P/'completion.json').write_text(json.dumps(completion,indent=2)+'\n')
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
manifest={str(p.relative_to(P)):sha(p) for p in sorted(P.rglob('*')) if p.is_file() and '__pycache__' not in p.parts and p.name!='artifact_manifest.json'}
(P/'artifact_manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
sync()
for path,h in manifest.items():assert sha(DEST/path)==h
assert len(re.findall(r'^- \[x\] \*\*EN-',task.read_text(),re.M))==20
assert 'execution is not started' not in masterpath.read_text()
print(json.dumps(completion))
print('Word counts:',json.dumps(words))
