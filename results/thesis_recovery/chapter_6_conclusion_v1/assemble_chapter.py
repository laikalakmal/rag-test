from pathlib import Path
import csv,importlib.util,json,re,unicodedata
from workflow import P,V,DEST,NAME,mark
spec=importlib.util.spec_from_file_location('checked_registry',P.parent/'chapter_1_2_completion_v1/references.py')
module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);R=module.R
raw='\n\n'.join(f.read_text().strip() for f in sorted((P/'parts').glob('*.md')))+'\n'
keys=sorted(set(re.findall(r'@cite\{([^}]+)\}',raw)))
normal=lambda s:''.join(c for c in unicodedata.normalize('NFKD',s.casefold()) if not unicodedata.combining(c))
def cluster(m):
    source=list(dict.fromkeys(re.findall(r'@cite\{([^}]+)\}',m.group())))
    source.sort(key=lambda k:(normal(R[k]['authors']),R[k]['year']))
    return '('+'; '.join(f"[{R[k]['citation_name']}, {R[k]['year']}]({R[k]['url']})" for k in source)+')'
body=re.sub(r'@cite\{[^}]+\}(?:[ \t]+@cite\{[^}]+\})*',cluster,raw)
assert '@cite' not in body
(P/'DRAFT_MARKED.md').write_text(raw);(P/NAME).write_text(body)
subset='# Chapter 6 reference subset\n\n'+'\n\n'.join(module.apa(k) for k in sorted(keys,key=lambda k:(normal(R[k]['authors']),R[k]['year'])))+'\n'
(P/'REFERENCES_CHAPTER_6.md').write_text(subset)
fresh={
'agentdojo':'Original HTML v3 §3.4: separate benign utility, utility under attack and targeted attacker success; used only as a precedent for a proposed extension.',
'corrupt':'Original v2 abstract: a single poisoned text is inserted into the knowledge collection; the natural-retrieval extension is a proposal for this testbed.',
'ragas':'Original EACL abstract: context relevance, faithful use and generated-response quality are distinct evaluation dimensions.',
'spotlight':'Original abstract and previously checked method: source-signalling transformations; future mechanism context, no local outcome extrapolation.',
'struq':'Final USENIX abstract/metadata: secure frontend plus a specially trained model for structured queries.',
'secalign':'Original abstract/metadata: secure/insecure preference pairs and preference optimization; preprint citation retained from the active bibliography.'}
assert set(keys)==set(fresh)
record={k:{**R[k],'Conclusion_Check_Date':'2026-11-15','Conclusion_Source_Check':fresh[k]} for k in keys}
(P/'verified_conclusion_sources.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n')
md='# Primary-source checks for Chapter 6\n\nChecked 15 November 2026. The conclusions synthesize this study\'s own Methods, Results and Discussion. External citations support only the named evaluation/defense precedents in future work. Their original pages were rechecked, and reference identities are retained from the active verified master bibliography.\n\n| Source | Supported use | Primary source |\n|---|---|---|\n'
for k in keys:md+=f"| {R[k]['citation_name']} ({R[k]['year']}) | {fresh[k]} | [{R[k]['title']}]({R[k]['url']}) |\n"
md+='\nAll six cited identities already occur in the 52-entry active bibliography; it is unchanged. No new reference or published numerical result is introduced. A broader literature synthesis belongs to Chapters 2 and 5.\n'
(P/'REFERENCE_VERIFICATION.md').write_text(md)
claims=[];section=''
for block in raw.split('\n\n'):
    if block.startswith('#'):section=block.splitlines()[0]
    source=list(dict.fromkeys(re.findall(r'@cite\{([^}]+)\}',block)))
    if source:claims.append({'ID':f'C6-L{len(claims)+1:02}','Section':section,'Source_Keys':'; '.join(source),'Source_URLs':'; '.join(R[k]['url'] for k in source),'Context':re.sub(r'@cite\{[^}]+\}','',block).strip(),'Use':'Prior-method precedent for a proposed future extension; no outcome claimed for this testbed.'})
with (P/'literature_claim_register.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(claims[0]));w.writeheader();w.writerows(claims)
stats={'words':len(body.split()),'main_sections':len(re.findall(r'^## \d',body,re.M)),'subsections':len(re.findall(r'^### \d',body,re.M)),'tables':len(re.findall(r'^\*Table ',body,re.M)),'new_figures':0,'references':len(keys),'literature_contexts':len(claims)}
(P/'chapter_statistics.json').write_text(json.dumps(stats,indent=2)+'\n')
mark('C6-06','Assembled the chapter and six unchanged RQ crosswalks; rechecked six existing primary sources for future-mechanism/evaluation precedents, with APA citations and a reference subset.',['DRAFT_MARKED.md',NAME,'REFERENCE_VERIFICATION.md','verified_conclusion_sources.json','REFERENCES_CHAPTER_6.md','literature_claim_register.csv'])
print(json.dumps(stats))
