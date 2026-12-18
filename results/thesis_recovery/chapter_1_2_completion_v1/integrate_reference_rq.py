from pathlib import Path
import re,json,csv,shutil,unicodedata,hashlib
from workflow import P,ROOT,V,DEST,mark
from references import R,apa
order=lambda k:(''.join(c for c in unicodedata.normalize('NFKD',R[k]['authors'].casefold()) if not unicodedata.combining(c)),R[k]['year'],R[k]['title'].casefold())
bib='# References\n\n'+'\n\n'.join(apa(k) for k in sorted(R,key=order))+'\n'
(P/'MASTER_BIBLIOGRAPHY.md').write_text(bib);shutil.copy2(P/'MASTER_BIBLIOGRAPHY.md',V/'MASTER_BIBLIOGRAPHY.md');shutil.copy2(P/'MASTER_BIBLIOGRAPHY.md',V/'artifacts/MASTER_BIBLIOGRAPHY.md')
ch4=(P/'inputs/CHAPTER_4_RESULTS.md').read_text()
old="The principal quantitative defense findings are consequently drawn from the reviewed D1/D2 populations and their defined endpoints. This use of baseline evidence supports RQ1's contextual component. The question's stronger wording about intrinsic vulnerability across alignment paradigms is not established by this task-specific inventory, and no baseline-to-defense causal reduction is calculated."
new="The principal quantitative defense findings are consequently drawn from the reviewed D1/D2 populations and their defined endpoints. The baseline contributes the execution-context component of RQ1, while the defense modules supply model-specific response/completion profiles under their recorded conditions. This separation retains the baseline's contribution and the actual comparison scope."
assert old in ch4;ch4=ch4.replace(old,new)
begin=ch4.index('The following table relates the existing research topics');end=ch4.index('*Table 4.15.',begin)
newmap=json.loads((P/'research_questions.json').read_text())
answers=[
'The baseline archive preserves 2,270 sessions with traceable model/termination context; defended profiles show differing exposure, reviewed outcomes and completion under recorded settings.',
'D1 and D2 have distinct recorded admission/impact profiles; D1 preparation strata and D2 source/objective breakdowns explain variation within those profiles.',
'Prepared/formal documents attain high recorded admission; saved semantic and paired lexical analyses characterize how documents engage the respective rules.',
'Most model groups add reviewed successes after round one; reviewed success, recorded bypass and step-limit observations remain distinct.',
'No benign content loss is observed under the specified D1 safe-query and D2 benign-sweep checks; D1 threshold sensitivity identifies loss at higher tested values.',
'Query relevance rises markedly during D1 preparation; same-round outcome associations are modest and vary with model/text pair rather than defining a universal relationship.'
]
table="The six questions introduced in §1.2.3 organize the results below. Each answer refers to the measured population and endpoint defined in Chapter 3; the question-to-evidence map retains the supporting tables and source identifiers.\n\n| Question | Measured answer | Main results | Interpretation |\n|---|---|---|---|\n"
for r,a in zip(newmap,answers):table+=f"| **{r['RQ']}: {r['Theme']}** — {r['Question']} | {a} | §§{r['Results']} | {r['Interpretation']} |\n"
ch4=ch4[:begin]+table+'\n'+ch4[end:]
ch4=ch4.replace('*Table 4.15. Coverage of the existing research questions.','*Table 4.15. Answers to the research questions in Chapter 1.')
# Remove any older unchanged-question wording in the table caption while keeping actual result boundaries.
ch4=re.sub(r'\*Table 4\.15\.[^\n]*\*','*Table 4.15. Answers to the six research questions. The question-to-evidence crosswalk links the operational wording to the unchanged experimental observations and source tables.*',ch4)
(P/'CHAPTER_4_RESULTS_ALIGNED.md').write_text(ch4);shutil.copy2(P/'CHAPTER_4_RESULTS_ALIGNED.md',V/'CHAPTER_4_RESULTS.md');shutil.copy2(P/'CHAPTER_4_RESULTS_ALIGNED.md',V/'artifacts/CHAPTER_4_RESULTS.md')
# Keep a current live map; old package maps remain immutable records of earlier wording.
shutil.copy2(P/'research_question_map.csv',V/'RESEARCH_QUESTION_EVIDENCE_MAP.csv')
for name in ['CONSOLIDATED_RESEARCH_DECISIONS.md','Thesis_Content_Analysis.md','THESIS_KNOWLEDGE_INDEX.md','MASTER_THESIS_KNOWLEDGE_INDEX.md']:
    path=V/name
    if name not in ['CONSOLIDATED_RESEARCH_DECISIONS.md','Thesis_Content_Analysis.md'] and not (P/'inputs'/name).exists():shutil.copy2(path,P/'inputs'/name)
    note=f'> **Chapters 1–2 and citation alignment — 15 November 2026:** The current [Introduction]({V}/CHAPTER_1_INTRODUCTION.md) and [Related Research]({V}/CHAPTER_2_RELATED_RESEARCH.md) use the verified primary-source registry in [the completion package]({DEST}/README.md). The user approved refinement of six RQ themes to the completed evidence; Chapter 4 answers and the live evidence map are aligned. The active APA bibliography supersedes conflicting older citation metadata. Earlier material below is preserved as discovery/development context.\n\n'
    content=path.read_text()
    if not content.startswith('> **Chapters 1–2 and citation alignment'):path.write_text(note+content)
oldgap=V/'LITERATURE_REVIEW_SYNTHESIS_AND_GAP.md'
if not (P/'inputs'/oldgap.name).exists():shutil.copy2(oldgap,P/'inputs'/oldgap.name)
ch2=(P/'CHAPTER_2_RELATED_RESEARCH.md').read_text()
syn='# Literature synthesis and study positioning\n\nCurrent synthesis from Chapter 2. Prior versions remain preserved in the completion package.\n\n'+ch2[ch2.index('## 2.7 Comparative Synthesis'):ch2.index('## 2.8 Chapter Summary')]
oldgap.write_text(syn);(P/'LITERATURE_REVIEW_SYNTHESIS_AND_GAP.md').write_text(syn)
search='''# Search, verification and selection record

**Date checked:** 15 November 2026. **Review type:** targeted critical narrative review.

Starting points were the project's prior bibliography, Research Papers index, thesis knowledge indices, completed Methods/Results and university format file. Verification used direct original-paper URLs plus targeted searches for exact titles and final proceedings records. Search themes included formal prompt-injection evaluation, InjecAgent, adaptive agent attacks, BIPIA, StruQ/SecAlign, RAGAs, detection/removal and encoding perturbations. Original ACL/USENIX/NeurIPS records and author-hosted/arXiv versions were preferred; model/dataset/software descriptions used their official cards/documentation. Third-party summaries were discovery results, not claim authorities.

Core full-text sections were inspected for adaptive attacks, AgentDojo reporting, spotlighting transformations, StruQ frontend/training, SecAlign preference construction and detection/removal findings. Publisher pages blocked by access controls were not treated as read full text; a checked author/institutional version or official metadata was used instead. The Bad Characters institutional deposit supplies published metadata and its original paper. The RAG, attention and instruction-following proceedings pages identify their published venue and authors. No citation is assigned a made-up page range to fill missing metadata.

Recent 2026 preprints were retained when directly relevant, with version-aware citation and their results described as author-reported. Search coverage is not presented as a systematic-review census. No selection count, date-range exhaustiveness or screening protocol is invented. The active reference set is the set actually cited in the completed chapters; older omitted references remain in the preserved bibliography.
'''
(P/'SEARCH_AND_SELECTION_LOG.md').write_text(search)
quant=[{'Source':'injecagent','Claim':'1054 cases, 17 user tools, 62 attacker tools','Checked':'original ACL abstract'}, {'Source':'adaptive','Claim':'eight evaluated defenses; author-reported ASR above 50% under that protocol','Checked':'final ACL abstract and original Sections 3–6'}, {'Source':'xstest','Claim':'original 250 safe and 200 unsafe contrasts','Checked':'original NAACL abstract'}, {'Source':'minilmcard','Claim':'384-dimensional representations','Checked':'official model card'}, {'Source':'project','Claim':'2354 review-valid fixed-payload executions and 798 review-valid formal cases','Checked':'Chapter 4 Table 4.1 and checked static/adaptive summary tables'}]
(P/'quantitative_claim_checks.json').write_text(json.dumps(quant,indent=2)+'\n')
mark('C12-11',f'Installed the {len(R)}-entry active APA bibliography, aligned six approved RQs and Chapter 4 answers, preserved prior metadata and updated live synthesis/indices.',['MASTER_BIBLIOGRAPHY.md','CHAPTER_4_RESULTS_ALIGNED.md','research_question_map.csv','SEARCH_AND_SELECTION_LOG.md','quantitative_claim_checks.json'])
print('Integrated active references:',len(R),'; Chapter 4 RQ-only reporting alignment complete.')
