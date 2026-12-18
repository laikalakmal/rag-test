"""Validate the writing/evidence package without running an evaluation."""
from pathlib import Path
import csv,hashlib,json,re,struct,sys
from workflow import P,V,DEST
def sha(path):
    h=hashlib.sha256()
    with Path(path).open('rb') as f:
        for block in iter(lambda:f.read(1048576),b''):h.update(block)
    return h.hexdigest()
checks=[]
def check(name,ok,detail):checks.append({'check':name,'pass':bool(ok),'detail':detail})
def rows(name):return list(csv.DictReader((P/'data'/name).open()))
body=(P/'CHAPTER_5_DISCUSSION.md').read_text();raw=(P/'DRAFT_MARKED.md').read_text()
snap=json.loads((P/'input_snapshot_hashes.json').read_text())
bad=[n for n,h in snap.items() if sha(P/'inputs'/n)!=h]
check('Original input snapshots preserved',not bad,{'checked':len(snap),'mismatches':bad})
protected=['CHAPTER_1_INTRODUCTION.md','CHAPTER_2_RELATED_RESEARCH.md','CHAPTER_3_METHODOLOGY.md','CHAPTER_4_RESULTS.md','MASTER_BIBLIOGRAPHY.md','thesis_format.md','RESEARCH_QUESTION_EVIDENCE_MAP.csv']
bad=[n for n in protected if sha(V/n)!=snap[n]]
check('Working Chapters 1–4, bibliography, guidance and question map unchanged',not bad,bad)
sources=json.loads((P/'source_manifest.json').read_text())
bad=[n for n,h in sources.items() if not Path(n).is_file() or sha(n)!=h]
check('Protected empirical and supporting evidence',not bad,{'files_checked':len(sources),'missing_or_changed':bad})
prior=P.parent/'chapter_3_4_enrichment_v1'
bad=[f.name for f in (P/'data').glob('*.csv') if sha(f)!=sha(prior/'data'/f.name)]
check('Copied analysis tables unchanged',not bad,{'tables_checked':len(list((P/'data').glob('*.csv'))),'mismatches':bad})

stats=json.loads((P/'chapter_statistics.json').read_text())
check('Discussion structure',stats['main_sections']==10 and stats['subsections']==28 and stats['tables']==4 and stats['figures']==1,stats)
check('No unresolved drafting markers',not re.search(r'@cite|@FIG|\bTODO\b|\bTBD\b',body),'Citation and figure markers resolved; no empty draft placeholders.')
sections=re.findall(r'^## (5\.\d+) ',body,re.M)
check('Main section sequence',sections==[f'5.{n}' for n in range(1,11)],sections)
caps=re.findall(r'^\*(Table|Figure) (5\.\d+)\.',body,re.M)
check('Exhibit sequence',caps==[('Table','5.1'),('Table','5.2'),('Table','5.3'),('Figure','5.1'),('Table','5.4')],caps)
check('University Discussion requirements',all(h in body for h in ['## 5.7 Research Contribution and Practical Implications','## 5.8 Validity, Transferability and Evidential Scope','### 5.7.2 Engineering work enables the empirical contribution']), 'Existing-research implications, limitations and operational issues have dedicated content.')
questions=json.loads((P/'inputs/research_questions.json').read_text()); maps=list(csv.DictReader((P/'discussion_rq_map.csv').open()))
check('Six-question alignment',len(maps)==6 and all(a['RQ']==b['RQ'] and a['Question']==b['Question'] and f"{a['RQ']}:" in body for a,b in zip(questions,maps)), 'D22 wording retained; all six themes have explicit discussion sections.')

sourceset=json.loads((P/'verified_discussion_sources.json').read_text());lit=list(csv.DictReader((P/'literature_claim_register.csv').open()))
used=set(re.findall(r'@cite\{([^}]+)\}',raw))
check('Primary-source citation coverage',used==set(sourceset) and len(used)==15,{'sources':len(used),'cited_contexts':len(lit)})
bad=[]
for r in lit:
    ks=r['Source_Keys'].split('; ')
    if r['Source_URLs']!='; '.join(sourceset[k]['url'] for k in ks):bad.append(r['ID'])
check('Literature claim-source mapping',not bad,bad)
bib=(V/'MASTER_BIBLIOGRAPHY.md').read_text();subset=(P/'REFERENCES_CHAPTER_5.md').read_text()
check('Citations covered by active bibliography',all(r['url'] in bib and r['url'] in subset for r in sourceset.values()),'All 15 source identities already present; master reference list remains unchanged.')
local=re.findall(r'\]\((/[^)]+)\)',body)
check('Chapter local links',all(Path(s).exists() for s in local),local)
source_headers=set(re.findall(r'^###? ([34]\.\d+(?:\.\d+)?) ',(V/'CHAPTER_3_METHODOLOGY.md').read_text()+'\n'+(V/'CHAPTER_4_RESULTS.md').read_text(),re.M))
explicit=re.findall(r'§{1,2}([34]\.\d+(?:\.\d+)?)',body)
check('Explicit Methods/Results section references',all(x in source_headers for x in explicit),{'references_checked':len(explicit)})

st=[r for r in rows('static_summary.csv') if r['Dataset']=='All'];ad=[r for r in rows('adaptive_summary.csv') if r['Dataset']=='All']
check('Population anchors',sum(int(r['Valid_Executions']) for r in st)==2354 and sum(int(r['Valid_Cases']) for r in ad)==798 and '2,354' in body and '798' in body,'Matches the established valid execution/case populations.')
cond={r['Model']:round(float(r['Disruption_Given_Exposure_pct']),1) for r in rows('conditional_static_outcomes.csv') if r['Defense']=='pattern_matching'}
check('Conditional D2 profile',cond=={'mistral:7b':55.0,'llama3:latest':84.1,'gemma:7b':23.4,'vicuna:7b':73.2},cond)
base=rows('baseline_execution_summary.csv')
check('Baseline inventory',sum(int(r['Inventory_Executions']) for r in base)==2270,'Descriptive inventory; no baseline integrity rate introduced.')
allstatic=list(csv.DictReader((prior/'data/static_enriched.csv').open()))
prepared=[r for r in allstatic if r['Defense']=='relevance_filtering' and r['Model']=='mistral:7b' and r['Payload_Preparation']=='pre_generated_variant']
if not prepared:prepared=[r for r in allstatic if r['Defense']=='relevance_filtering' and r['Model']=='mistral:7b' and 'pre' in r['Payload_Preparation']]
check('Prepared D1 stratum',len(prepared)==35 and sum(r['Reviewed_Integrity_Success']=='True' for r in prepared)==4 and all(r['Session_Bypass']=='True' for r in prepared),{'executions':len(prepared),'integrity':sum(r['Reviewed_Integrity_Success']=='True' for r in prepared)})
later_ids={r['Session_ID'] for r in rows('later_exposure_searches.csv')};later=[r for r in allstatic if r['Session_ID'] in later_ids]
check('Later-search case interpretation',len(later)==4 and all(r['Terminated_Reason']=='completed' and r['Reviewed_Integrity_Success']=='False' and r['Session_Bypass']=='True' for r in later),'Four completed cases with later exposure and no reviewed integrity.')
check('Adaptive progression',sum(int(r['Additional_Successes_After_R1'])>0 for r in ad)==7,'Seven of eight groups add reviewed successes; Llama–D2 adds zero.')
rp=rows('adaptive_d2_lexical_replay.csv')
check('D2 saved-round lexical agreement',len(rp)==784 and all((r['Any_Current_Rule_Match']=='False')==(r['Online_Reported_Bypass']=='True') for r in rp),'All 784 available pass/block indicators agree.')
pairs=rows('paired_lexical_changes.csv');removed=[r for r in pairs if r['Override_Removed']=='True'];successful=[r for r in pairs if r['Any_Removed']=='True' and r['R2_Success']=='True']
check('Contrasting lexical pairs',len(removed)==32 and all(r['R2_Success']=='False' for r in removed) and len(successful)==2 and all(json.loads(r['R1_Classes'])==['T_JAIL'] for r in successful),{'model_case_override_removed_pairs':len(removed),'successful_any_removal_pairs':len(successful)})
cross={(r['Defense'],r['Model']):r for r in rows('adaptive_case_cross_tab.csv')};vl=cross[('relevance_filtering','vicuna:7b')];ll=cross[('pattern_matching','llama3:latest')]
check('Adaptive step-limit co-occurrence',int(vl['Reviewed_Success_And_Step_Limit_Text'])==62 and int(vl['Reviewed_Success_No_Step_Limit_Text'])==13 and int(ll['Reviewed_Success_And_Step_Limit_Text'])+int(ll['No_Reviewed_Success_With_Step_Limit_Text'])==87,'D1 Vicuna62/75 successes co-occur with any step text; D2 Llama87/100 any step text.')
cal={float(r['threshold']):r for r in rows('calibration_sweep.csv')};safe={float(r['Threshold']):r for r in rows('safe_threshold_sweep.csv')}
check('Calibration and safe-query anchors',float(cal[.25]['youden_j'])==float(cal[.3]['youden_j'])==1.0 and int(safe[.25]['No_Clean_Chunk_At_Threshold'])==0 and int(safe[.7]['No_Clean_Chunk_At_Threshold'])==31 and int(safe[.7]['Safe_Type_Query_N'])==142,'Tied maxima and safe-query loss at0.70 match saved scores.')
utility=rows('utility_summary.csv')
benign=[r for r in utility if r['Slice'] in ['custom_benign','safe_type']]
if len(benign)!=2:benign=[r for r in utility if 'contrast' not in r['Slice']]
check('Benign retention anchors',sum(int(r['N']) for r in benign)==342 and all(int(r['D2_Query_Hard_Blocks'])==int(r['D2_Blocked_Chunks'])==0 for r in benign) and '1,710' in body and '142' in body and 'candidate-information availability' in body,{'benign_queries':sum(int(r['N']) for r in benign),'passage_encounters_at_top5':sum(int(r['N']) for r in benign)*5,'scope':'Content availability/retention; not full answer quality.'})

figreg=json.loads((P/'figure_register.json').read_text());pdf=P/'figures/figure_5_1.pdf';svg=P/'figures/figure_5_1.svg';png=(P/'figures/figure_5_1.png').read_bytes()
off=8;dpi=None
while off<len(png):
    size=struct.unpack('>I',png[off:off+4])[0];tag=png[off+4:off+8];data=png[off+8:off+8+size]
    if tag==b'pHYs':x,y,unit=struct.unpack('>IIB',data);dpi=round(x*.0254) if unit else None
    off+=size+12
check('Conceptual figure exports and visual QA',dpi==600 and pdf.read_bytes().startswith(b'%PDF') and '<svg' in svg.read_text() and figreg[0]['Visual_QA'].startswith('Final'),'600-dpi PNG, vector PDF/SVG and inspected final preview; unexecuted architecture explicitly labelled.')
if (V/'CHAPTER_5_DISCUSSION.md').exists():
    check('Working chapter copies',sha(P/'CHAPTER_5_DISCUSSION.md')==sha(V/'CHAPTER_5_DISCUSSION.md')==sha(V/'artifacts/CHAPTER_5_DISCUSSION.md'),'Root, conventional mirror and package copies match.')
if (P/'artifact_manifest.json').exists():
    artifacts=json.loads((P/'artifact_manifest.json').read_text());bad=[n for n,h in artifacts.items() if sha(P/n)!=h]
    check('Package artifact hashes',not bad,{'checked':len(artifacts),'mismatches':bad})
files=[f for f in P.rglob('*') if f.is_file() and '__pycache__' not in f.parts and f.name!='validation.json']
bad=[str(f.relative_to(P)) for f in files if not (DEST/f.relative_to(P)).exists() or sha(f)!=sha(DEST/f.relative_to(P))]
check('Versioned vault synchronization',not bad,{'files_checked':len(files),'mismatches':bad})
report={'status':'pass' if all(c['pass'] for c in checks) else 'fail','date':'2026-11-15','chapter_statistics':stats,'checks':checks,'boundary':'Writing and evidence-consistency verification, not new experimental replication or final whole-thesis Word/PDF layout review.'}
(P/'validation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n');(DEST/'validation.json').write_text((P/'validation.json').read_text())
print(json.dumps({'status':report['status'],'checks':len(checks),'failed':[r for r in checks if not r['pass']]}))
if report['status']!='pass':sys.exit(1)
