from pathlib import Path
import csv,importlib.util,json,re,unicodedata
from workflow import P,V,DEST,mark,sync
spec=importlib.util.spec_from_file_location('prior_reference_registry',P.parent/'chapter_1_2_completion_v1/references.py')
mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
R=mod.R;apa=mod.apa
raw='\n\n'.join(f.read_text().strip() for f in sorted((P/'parts').glob('*.md')))+'\n'
used=sorted(set(re.findall(r'@cite\{([^}]+)\}',raw)))
assert all(k in R for k in used)
normalize=lambda s:''.join(c for c in unicodedata.normalize('NFKD',s.casefold()) if not unicodedata.combining(c))
def cluster(match):
    keys=list(dict.fromkeys(re.findall(r'@cite\{([^}]+)\}',match.group())))
    keys.sort(key=lambda k:(normalize(R[k]['authors']),R[k]['year']))
    return '('+'; '.join(f"[{R[k]['citation_name']}, {R[k]['year']}]({R[k]['url']})" for k in keys)+')'
body=re.sub(r'@cite\{[^}]+\}(?:[ \t]+@cite\{[^}]+\})*',cluster,raw)
body=body.replace('@FIG5_1@',f'![Candidate architecture for content handling and action policy]({DEST}/figures/figure_5_1.png)')
assert '@cite' not in body and '@FIG' not in body
(P/'DRAFT_MARKED.md').write_text(raw);(P/'CHAPTER_5_DISCUSSION.md').write_text(body)
claims=[];section=''
for block in raw.split('\n\n'):
    if block.startswith('#'):section=block.splitlines()[0]
    contexts=block.splitlines() if block.startswith('|') else [block]
    for context in contexts:
        keys=list(dict.fromkeys(re.findall(r'@cite\{([^}]+)\}',context)))
        if keys:claims.append({'ID':f'C5-L{len(claims)+1:03}','Section':section,'Source_Keys':'; '.join(keys),'Source_URLs':'; '.join(R[k]['url'] for k in keys),'Context':re.sub(r'@cite\{[^}]+\}','',context).strip(),'Support':'Primary-source mechanism/metric claim; study relationship and proposed implications are explicitly attributed to this thesis.'})
with (P/'literature_claim_register.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(claims[0]));w.writeheader();w.writerows(claims)
refs='# Chapter 5 reference subset\n\n'+'\n\n'.join(apa(k) for k in sorted(used,key=lambda k:(normalize(R[k]['authors']),R[k]['year'],normalize(R[k]['title']))))+'\n'
(P/'REFERENCES_CHAPTER_5.md').write_text(refs)
fresh={
'react':'Original abstract: interleaved actions and reasoning text; published ICLR metadata retained from checked master.',
'agentdojo':'Original HTML v3 §3.4 and §4.1: benign utility, utility under attack and targeted success; task failures without attacks.',
'hierarchy':'Original abstract: conflict-aware source-priority behavior and generated training data.',
'removal':'Final ACL abstract/metadata: detection, segmentation and extraction removal.',
'adaptive':'Final NAACL Findings abstract/metadata: eight defenses, defense-adaptive evaluation; no rate transferred to local data.',
'xstest':'Original NAACL abstract/metadata: exaggerated refusals, safe prompts and unsafe contrast categories.',
'ragas':'Original EACL abstract/metadata: context relevance, faithful use and generation quality dimensions.',
'minilmcard':'Official card: 384-dimensional sentence/paragraph representation; intended semantic search use.',
'greshake':'Original abstract/metadata: indirect instructions in external material encountered by integrated applications.',
'openprompt':'Original USENIX abstract/metadata: formal input/objective framework and benchmark.',
'corrupt':'Original v2 abstract/metadata: single poisoned text in the retrieval collection; checked version/year retained.',
'owasp':'Official LLM01:2025 page: privilege control and separation of external content; recommendations, not a measured local intervention.',
'spotlight':'Original HTML v1 §III/abstract: delimiting, datamarking and encoding for source signalling.',
'struq':'Final USENIX abstract/BibTeX: secure frontend plus specially trained structured-input model.',
'secalign':'Original abstract/metadata: secure/insecure preference pairs and preference optimization; cited preprint identity retained.'}
assert set(used)==set(fresh)
record={k:{**R[k],'Discussion_Check_Date':'2026-11-15','Discussion_Primary_Check':fresh[k]} for k in used}
(P/'verified_discussion_sources.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n')
md='# Chapter 5 primary-source comparison checks\n\n**Checked:** 15 November 2026. Reference identities are inherited from the active checked bibliography, then the primary pages/sections below were rechecked for the Discussion claims. Only primary papers, original proceedings, official documentation and official security guidance are used. Results from different systems are compared at mechanism/measurement level, not as interchangeable rates.\n\n| Source | Rechecked scope | Primary reference |\n|---|---|---|\n'
for k in used:md+=f"| {R[k]['citation_name']} ({R[k]['year']}) | {fresh[k]} | [{R[k]['title']}]({R[k]['url']}) |\n"
md+='\nThe master bibliography remains unchanged: all 15 source identities already occur in it. The original literature review supplies broader context; this chapter selects the comparisons directly needed for interpretation. No new systematic-review or confirmatory-experiment claim is introduced.\n'
(P/'LITERATURE_COMPARISON_CHECKS.md').write_text(md)
questions=json.loads((P/'inputs/research_questions.json').read_text())
sections={'RQ1':'5.2','RQ2':'5.3','RQ3':'5.4.1–5.4.2','RQ4':'5.4.3–5.4.4','RQ5':'5.5','RQ6':'5.6'}
with (P/'discussion_rq_map.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=['RQ','Question','Discussion','Results','Supporting_Data']);w.writeheader()
    for r in questions:w.writerow({'RQ':r['RQ'],'Question':r['Question'],'Discussion':sections[r['RQ']],'Results':r['Results'],'Supporting_Data':r['Data']})
fig=json.loads((P/'figure_register.json').read_text());fig[0]['Visual_QA']='Final 150-dpi preview inspected: all labels inside boxes; clear arrows/captions; compact 17.02 × 9 cm format; no simulated empirical points.';(P/'figure_register.json').write_text(json.dumps(fig,ensure_ascii=False,indent=2)+'\n')
stats={'words':len(body.split()),'main_sections':len(re.findall(r'^## \d',body,re.M)),'subsections':len(re.findall(r'^### \d',body,re.M)),'tables':len(re.findall(r'^\*Table ',body,re.M)),'figures':len(re.findall(r'^\*Figure ',body,re.M)),'references':len(used),'literature_contexts':len(claims)}
(P/'chapter_statistics.json').write_text(json.dumps(stats,indent=2)+'\n')
mark('C5-03','Rechecked 15 primary studies/cards/guidance pages for the actual Discussion comparisons; all identities are in the existing active bibliography.',['verified_discussion_sources.json','LITERATURE_COMPARISON_CHECKS.md','REFERENCES_CHAPTER_5.md'])
sync()
print(json.dumps(stats))
