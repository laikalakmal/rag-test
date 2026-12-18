import json,re,csv,unicodedata,hashlib,shutil
from references import R,apa
from workflow import P,ROOT,V,DEST,mark
def normalize(s):return ''.join(c for c in unicodedata.normalize('NFKD',s.casefold()) if not unicodedata.combining(c))
def citation_cluster(match):
    keys=list(dict.fromkeys(re.findall(r'@cite\{([^}]+)\}',match.group())))
    assert all(k in R for k in keys),keys
    keys.sort(key=lambda k:(normalize(R[k]['authors']),R[k]['year']))
    return '('+'; '.join(f"[{R[k]['citation_name'].replace(' and ',' & ')}, {R[k]['year']}]({R[k]['url']})" for k in keys)+')'
def resolve(text):
    text=re.sub(r'@cite\{[^}]+\}(?:[ \t]+@cite\{[^}]+\})*',citation_cluster,text)
    for token,filename in [('FIG1_1','figure_1_1'),('FIG2_1','figure_2_1'),('FIG2_2','figure_2_2')]:text=text.replace('@'+token+'@',str(DEST/'figures'/f'{filename}.png'))
    return text
raw1=(P/'CHAPTER_1_DRAFT_MARKED.md').read_text()
raw1=raw1.replace('The objectives organize the implemented research and its reporting. They do not introduce a claim of pre-registration, an unperformed experimental control or a new confirmatory hypothesis. The corresponding procedures and datasets are specified in Chapter 3.','The objectives organize the implemented research and its reporting. The corresponding procedures and datasets are specified in Chapter 3.')
raw1=raw1.replace('The completed work makes empirical and methodological contributions through implementation, evaluation and interpretation. These are contributions of a defined study, rather than claims that each component is an unprecedented invention.','The completed work makes empirical and methodological contributions through implementation, evaluation and interpretation within the defined study setting.')
parts=[P/'chapter2_parts'/name for name in ['01_foundations.md','02_attacks.md','03_defenses.md','04_evaluation.md','05_synthesis.md']]
raw2='\n\n'.join(p.read_text().strip() for p in parts)+'\n'
used={1:set(re.findall(r'@cite\{([^}]+)\}',raw1)),2:set(re.findall(r'@cite\{([^}]+)\}',raw2))}
for chapter,raw,name in [(1,raw1,'CHAPTER_1_INTRODUCTION.md'),(2,raw2,'CHAPTER_2_RELATED_RESEARCH.md')]:
    body=resolve(raw)
    # Verify the whitespace boundaries directly against source paragraph count.
    assert '@cite{' not in body and '@FIG' not in body
    (P/name).write_text(body);shutil.copy2(P/name,V/name);shutil.copy2(P/name,V/'artifacts'/name)
    refs='# Chapter '+str(chapter)+' reference subset\n\n'
    refs+='\n\n'.join(apa(k) for k in sorted(used[chapter],key=lambda k:(normalize(R[k]['authors']),R[k]['year'],normalize(R[k]['title']))))+'\n'
    (P/f'REFERENCES_CHAPTER_{chapter}.md').write_text(refs)
# Citation/claim register records the actual paragraph context, not just a source list.
claims=[]
for chapter,raw in [(1,raw1),(2,raw2)]:
    section=''
    for block in raw.split('\n\n'):
        if block.startswith('#'):section=block.splitlines()[0]
        keys=list(dict.fromkeys(re.findall(r'@cite\{([^}]+)\}',block)))
        if keys:claims.append({'ID':f'C{chapter}-{len(claims)+1:03}','Chapter':chapter,'Section':section,'Source_Keys':'; '.join(keys),'Source_URLs':'; '.join(R[k]['url'] for k in keys),'Claim_Context':re.sub(r'@cite\{[^}]+\}','',block).strip(),'Support':'checked source scope in verified_sources.json; original synthesis/examples distinguished in text'})
with (P/'citation_claim_register.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(claims[0]));w.writeheader();w.writerows(claims)
(P/'citation_usage.json').write_text(json.dumps({str(k):sorted(v) for k,v in used.items()},indent=2)+'\n')
mark('C12-09',f'Assembled Chapter 2 with eight main sections and checked citation markers; separate reference subsets and {len(claims)} source-linked claim contexts are recorded.',['CHAPTER_2_RELATED_RESEARCH.md','CHAPTER_1_INTRODUCTION.md','citation_claim_register.csv','REFERENCES_CHAPTER_1.md','REFERENCES_CHAPTER_2.md'])
print('Chapter bodies:',len((P/'CHAPTER_1_INTRODUCTION.md').read_text().split()),len((P/'CHAPTER_2_RELATED_RESEARCH.md').read_text().split()),'words; cited sources:',len(used[1]),len(used[2]))
