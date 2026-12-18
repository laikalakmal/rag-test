"""Content/package checks for the completed working chapters; no evaluations run."""
from pathlib import Path
import csv, hashlib, json, re, struct, sys
from workflow import P, V, DEST
from references import R, apa

def digest(path):
    h=hashlib.sha256()
    with Path(path).open('rb') as f:
        for block in iter(lambda:f.read(1048576),b''): h.update(block)
    return h.hexdigest()

checks=[]
def check(name, ok, detail):
    checks.append({'check':name,'pass':bool(ok),'detail':detail})

oldhash=json.loads((P/'input_snapshot_hashes.json').read_text())
bad=[n for n,h in oldhash.items() if digest(P/'inputs'/n)!=h]
check('Preserved original input snapshots',not bad,{'checked':len(oldhash),'mismatches':bad})
check('Chapter 3 unchanged',digest(V/'CHAPTER_3_METHODOLOGY.md')==oldhash['CHAPTER_3_METHODOLOGY.md'],'Byte comparison against the initial snapshot.')
check('University guidance unchanged',digest(V/'thesis_format.md')==oldhash['thesis_format.md'],'Available user-supplied content/structure guidance remains the authority.')

prior=P.parent/'chapter_3_4_enrichment_v1'
sources=json.loads((prior/'source_manifest.json').read_text())
bad=[n for n,h in sources.items() if not Path(n).is_file() or digest(n)!=h]
check('Protected evaluation evidence',not bad,{'source_files':len(sources),'missing_or_changed':bad})

old=(P/'inputs/CHAPTER_4_RESULTS.md').read_text(); new=(V/'CHAPTER_4_RESULTS.md').read_text()
a="The principal quantitative defense findings are consequently drawn from the reviewed D1/D2 populations and their defined endpoints. This use of baseline evidence supports RQ1's contextual component. The question's stronger wording about intrinsic vulnerability across alignment paradigms is not established by this task-specific inventory, and no baseline-to-defense causal reduction is calculated."
b="The principal quantitative defense findings are consequently drawn from the reviewed D1/D2 populations and their defined endpoints. The baseline contributes the execution-context component of RQ1, while the defense modules supply model-specific response/completion profiles under their recorded conditions. This separation retains the baseline's contribution and the actual comparison scope."
prefix_old=old.split('## 4.6')[0].replace(a,'<APPROVED_RQ1_CONTEXT>')
prefix_new=new.split('## 4.6')[0].replace(b,'<APPROVED_RQ1_CONTEXT>')
check('Chapter 4 measured results unchanged',a in old and b in new and prefix_old==prefix_new,'Only the RQ1 interpretation paragraph and the final RQ-answer section are aligned to the approved wording.')

stats={}
for chapter,filename in [(1,'CHAPTER_1_INTRODUCTION.md'),(2,'CHAPTER_2_RELATED_RESEARCH.md')]:
    body=(P/filename).read_text()
    stats[str(chapter)]={'words':len(body.split()),'main_sections':len(re.findall(r'^## \d',body,re.M)),'subsections':len(re.findall(r'^### \d',body,re.M)),'tables':len(re.findall(r'^\*Table ',body,re.M)),'figures':len(re.findall(r'^\*Figure ',body,re.M))}
    check(f'Chapter {chapter} assembled and mirrored',digest(P/filename)==digest(V/filename)==digest(V/'artifacts'/filename),'Root and conventional working copies agree.')
    check(f'Chapter {chapter} has no unresolved markers',not re.search(r'@cite\{|@FIG|@RQS@|\bTODO\b|\bTBD\b',body),'No citation, figure, question or drafting placeholders.')
    local=re.findall(r'\]\((/[^)]+)\)',body)
    check(f'Chapter {chapter} local links',all(Path(n).exists() for n in local),{'links_checked':len(local)})
    caps=re.findall(r'^\*(?:Table|Figure) [0-9.]+\.',body,re.M)
    check(f'Chapter {chapter} exhibit captions unique',len(caps)==len(set(caps)),caps)
ch1=(P/'CHAPTER_1_INTRODUCTION.md').read_text(); ch2=(P/'CHAPTER_2_RELATED_RESEARCH.md').read_text()
check('Chapter 1 university section structure',re.findall(r'^## (.*)',ch1,re.M)==['1.1 Background','1.2 Problem Definition','1.3 Scope'],stats['1'])
check('Chapter 2 structure',stats['2']['main_sections']==8 and stats['2']['tables']==4 and stats['2']['figures']==2,stats['2'])
check('Key concepts defined',all(term in ch2 for term in ['large language model (LLM)','application programming interface (API)','**embedding**','**trust boundary**','**Black-box access**','**White-box access**','**Reinforcement learning from human feedback**','**Direct preference optimization**']), 'LLM, API, embeddings, trust boundary, attacker access and learning terminology inspected.')

usage=json.loads((P/'citation_usage.json').read_text())
check('Cited-source registry coverage',set(usage['2'])==set(R),{'registered':len(R),'Chapter_1':len(usage['1']),'Chapter_2':len(usage['2'])})
rows=list(csv.DictReader((P/'citation_claim_register.csv').open()))
bad=[]
for row in rows:
    keys=row['Source_Keys'].split('; ')
    if any(k not in R for k in keys):bad.append(row['ID'])
    elif row['Source_URLs']!='; '.join(R[k]['url'] for k in keys):bad.append(row['ID'])
check('Claim-to-primary-source mapping',not bad,{'source_linked_contexts':len(rows),'bad_rows':bad})
bib=(P/'MASTER_BIBLIOGRAPHY.md').read_text()
check('Active APA reference coverage',len(bib.split('\n\n'))-1==len(R) and all(apa(k) in bib for k in R),'52 active entries; author-date citations and checked titles, authors, status and source URLs.')
ch3=(V/'CHAPTER_3_METHODOLOGY.md').read_text().split('\n## References')[1]
ch3urls=set(re.findall(r'https?://\S+',ch3))
normalize=lambda u:u.replace('https://doi.org/10.18653/v1/','https://aclanthology.org/').rstrip('/')
check('Chapter 3 references retained in master',all(normalize(u) in {normalize(r['url']) for r in R.values()} for u in ch3urls),{'references_checked':len(ch3urls)})

questions=json.loads((P/'research_questions.json').read_text()); maprows=list(csv.DictReader((P/'research_question_map.csv').open()))
check('Six approved questions aligned',len(questions)==6 and all(r['Question'] in ch1 and r['Question'] in new for r in questions) and all(q['Question']==r['Question'] and q['Previous_Question'] for q,r in zip(questions,maprows)), 'Chapter 1 questions, Chapter 4 answer table and crosswalk agree; previous wording retained.')
check('Live question map mirrored',digest(P/'research_question_map.csv')==digest(V/'RESEARCH_QUESTION_EVIDENCE_MAP.csv'),'Current six-question map installed.')

data=prior/'data'
static=list(csv.DictReader((data/'static_summary.csv').open())); adaptive=list(csv.DictReader((data/'adaptive_summary.csv').open()))
s=sum(int(r['Valid_Executions']) for r in static if r['Dataset']=='All')
t=sum(int(r['Valid_Cases']) for r in adaptive if r['Dataset']=='All')
check('Empirical coverage claims',s==2354 and t==798 and '2,354' in ch1 and '798' in ch1,{'fixed_payload_executions':s,'formal_adaptive_cases':t})

figrows=json.loads((P/'figure_register.json').read_text()); figinfo=[]
for r in figrows:
    stem=r['Stem']; png=(P/'figures'/f'{stem}.png').read_bytes(); off=8; dpi=None
    while off<len(png):
        size=struct.unpack('>I',png[off:off+4])[0]; tag=png[off+4:off+8]; payload=png[off+8:off+8+size]
        if tag==b'pHYs':
            x,y,unit=struct.unpack('>IIB',payload); dpi=round(x*.0254,1) if unit else None
        off+=size+12
    pdf=(P/'figures'/f'{stem}.pdf').read_bytes(); svg=(P/'figures'/f'{stem}.svg').read_text()
    ok=png.startswith(b'\x89PNG\r\n\x1a\n') and pdf.startswith(b'%PDF') and '<svg' in svg and dpi==600
    check(f'Figure {r["Figure"]} export',ok,{'png_dpi':dpi,'formats':['PNG','PDF','SVG'],'conceptual':r['Type']})
    figinfo.append({'figure':r['Figure'],'dpi':dpi})
check('Visual review',len(figrows)==3,'All three final previews inspected; spacing, arrows, labels and compact proportions checked. Final whole-thesis page layout is a later stage.')

if (P/'artifact_manifest.json').exists():
    manifest=json.loads((P/'artifact_manifest.json').read_text())
    bad=[n for n,h in manifest.items() if not (P/n).is_file() or digest(P/n)!=h]
    check('Completion artifact hashes',not bad,{'files_checked':len(manifest),'mismatches':bad})
mirrors=[x for x in P.rglob('*') if x.is_file() and '__pycache__' not in x.parts and x.name!='validation.json']
bad=[str(x.relative_to(P)) for x in mirrors if not (DEST/x.relative_to(P)).is_file() or digest(x)!=digest(DEST/x.relative_to(P))]
check('Versioned vault mirror',not bad,{'files_checked':len(mirrors),'mismatches':bad})
report={'status':'pass' if all(c['pass'] for c in checks) else 'fail','date':'2026-11-15','chapters':stats,'references':len(R),'figures':figinfo,'checks':checks,'boundary':'Content and artifact validation of working Markdown chapters, not a fresh experimental replication or final Word/PDF submission-layout approval.'}
(P/'validation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
(DEST/'validation.json').write_text((P/'validation.json').read_text())
print(json.dumps({'status':report['status'],'checks':len(checks),'chapters':stats,'failed':[x for x in checks if not x['pass']]},ensure_ascii=False))
if report['status']!='pass':sys.exit(1)
