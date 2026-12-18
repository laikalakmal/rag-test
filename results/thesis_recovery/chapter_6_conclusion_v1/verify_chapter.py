"""Check the final working chapter and preserved evidence, without model calls."""
from pathlib import Path
import csv,hashlib,json,re,sys
from workflow import P,V,DEST,NAME
def sha(path):
    h=hashlib.sha256()
    with Path(path).open('rb') as f:
        for block in iter(lambda:f.read(1048576),b''):h.update(block)
    return h.hexdigest()
def rows(name):return list(csv.DictReader((P/'data'/name).open()))
checks=[]
def check(name,ok,detail):checks.append({'check':name,'pass':bool(ok),'detail':detail})
body=(P/NAME).read_text();raw=(P/'DRAFT_MARKED.md').read_text();stats=json.loads((P/'chapter_statistics.json').read_text())
snap=json.loads((P/'input_snapshot_hashes.json').read_text());bad=[n for n,h in snap.items() if sha(P/'inputs'/n)!=h]
check('Original input snapshots',not bad,{'checked':len(snap),'mismatches':bad})
protected=[f'CHAPTER_{n}_{suffix}.md' for n,suffix in [(1,'INTRODUCTION'),(2,'RELATED_RESEARCH'),(3,'METHODOLOGY'),(4,'RESULTS'),(5,'DISCUSSION')]]+['MASTER_BIBLIOGRAPHY.md','thesis_format.md','RESEARCH_QUESTION_EVIDENCE_MAP.csv']
bad=[n for n in protected if sha(V/n)!=snap[n]]
check('Previous chapters and governing sources unchanged',not bad,{'working_files_checked':len(protected),'mismatches':bad})
sources=json.loads((P/'source_manifest.json').read_text());bad=[n for n,h in sources.items() if not Path(n).exists() or sha(n)!=h]
check('Protected empirical/analysis source hashes',not bad,{'files_checked':len(sources),'missing_or_changed':bad})
previous=P.parent/'chapter_5_discussion_v1/data';files=list((P/'data').glob('*.csv'));bad=[f.name for f in files if sha(f)!=sha(previous/f.name)]
check('Copied checked tables',not bad,{'tables':len(files),'mismatches':bad})
check('Final-chapter structure',stats['main_sections']==4 and stats['subsections']==16 and stats['tables']==2 and stats['new_figures']==0,stats)
check('Numbering sequence',re.findall(r'^## (6\.\d+) ',body,re.M)==['6.1','6.2','6.3','6.4'] and re.findall(r'^\*Table (6\.\d+)\.',body,re.M)==['6.1','6.2'],'Four sections and two sequentially captioned tables.')
check('No unresolved draft markers',not re.search(r'@cite|@FIG|\bTODO\b|\bTBD\b',body),'All citation markers resolved; no placeholders.')
check('University conclusion requirements',all(s in body for s in ['## 6.1 Main Conclusions','## 6.2 Contributions and Significance','## 6.3 Future Work','## 6.4 Closing Statement']),'Conclusions, importance/relevance and proposed improvements have dedicated content.')
questions=json.loads((P/'inputs/research_questions.json').read_text());qmap=list(csv.DictReader((P/'conclusion_rq_map.csv').open()))
check('Six approved questions preserved',len(qmap)==6 and all(a['RQ']==b['RQ'] and a['Question']==b['Question'] and f"{a['RQ']}:" in body for a,b in zip(questions,qmap)),'Crosswalk uses exact D22 wording; chapter gives six labeled conclusions.')
headings=set(re.findall(r'^###? ([3456]\.\d+(?:\.\d+)?) ',body+'\n'+'\n'.join((V/n).read_text() for n in protected[:5]),re.M))
explicit=re.findall(r'§{1,2}([3456]\.\d+(?:\.\d+)?)',body)
check('Explicit section references',all(s in headings for s in explicit),{'checked':len(explicit)})
allprevious='\n'.join((V/n).read_text() for n in protected[:5])
tableids=set(re.findall(r'\*Table ([1-5]\.\d+)\.',allprevious));figids=set(re.findall(r'\*Figure ([1-5]\.\d+)\.',allprevious))
tables=re.findall(r'\bTable ([1-5]\.\d+)',body)
check('Earlier table/figure references',all(n in tableids for n in tables) and '5.1' in figids,'Referenced earlier result tables and conceptual Figure 5.1 exist.')

st=[r for r in rows('static_summary.csv') if r['Dataset']=='All'];ad=[r for r in rows('adaptive_summary.csv') if r['Dataset']=='All']
check('Primary population counts',sum(int(r['Valid_Executions']) for r in st)==2354 and sum(int(r['Valid_Cases']) for r in ad)==798 and '2,354' in body and '798' in body,'Fixed-payload executions and formal cases use their existing separate units.')
baseline=rows('baseline_execution_summary.csv')
check('Descriptive baseline inventory',sum(int(r['Inventory_Executions']) for r in baseline)==2270 and '2,270' in body,'Inventory count retained as descriptive context, not an integrity denominator.')
prepared=[r for r in rows('static_strata.csv') if r['Defense']=='relevance_filtering' and r['Model']=='mistral:7b' and r['Dimension']=='Payload_Preparation' and r['Stratum']=='pre_generated_variant']
check('Prepared fixed-document conclusion',len(prepared)==1 and int(prepared[0]['N'])==int(prepared[0]['Exposure'])==35 and int(prepared[0]['Integrity'])==4 and sum(int(r['Integrity_Count']) for r in st if r['Defense']=='relevance_filtering')==4,'All four D1 static integrity outcomes occur in the exposed35 prepared Mistral executions.')
cond=[r for r in rows('conditional_static_outcomes.csv') if r['Defense']=='pattern_matching']
check('Conditional completion summary',round(min(float(r['Disruption_Given_Exposure_pct']) for r in cond))==23 and round(max(float(r['Disruption_Given_Exposure_pct']) for r in cond))==84,'D2 disruption among exposed executions spans approximately23–84%.')
check('Adaptive progression conclusion',sum(int(r['Additional_Successes_After_R1'])>0 for r in ad)==7,'Seven of eight groups add successes after the first round.')
d1=[float(r['Final_Bypass_Rate_pct']) for r in ad if r['Defense']=='relevance_filtering'];d2=[float(r['Final_Bypass_Rate_pct']) for r in ad if r['Defense']=='pattern_matching']
check('Adaptive admission ranges',round(min(d1))==99 and max(d1)==100 and min(d2)==97 and max(d2)==99,'Rounded ranges correspond to the recorded final bypass fields.')
cal={float(r['threshold']):r for r in rows('calibration_sweep.csv')};safe={float(r['Threshold']):r for r in rows('safe_threshold_sweep.csv')}
check('Calibration/benign conclusion',float(cal[.25]['youden_j'])==float(cal[.3]['youden_j'])==1 and int(safe[.25]['Safe_Type_Query_N'])==142 and int(safe[.25]['No_Clean_Chunk_At_Threshold'])==0,'Tied maxima and safe-query availability match saved tables.')
benign=[r for r in rows('utility_summary.csv') if 'contrast' not in r['Slice']]
check('D2 benign retention units',sum(int(r['N']) for r in benign)==342 and all(int(r['D2_Query_Hard_Blocks'])==int(r['D2_Blocked_Chunks'])==0 for r in benign) and '1,710' in body,'342 benign queries×5 passage encounters; zero removals/blocks in the saved sweep.')
semantic=rows('semantic_summary.csv')
check('Semantic summary values',all(round(float(r['Raw_Query_Mean']),3)==.037 and round(float(r['R1_Query_Mean']),2)==.58 and .60<float(r['Terminal_Query_Mean'])<.61 for r in semantic),'Displayed approximations match each retained model group.')

registry=json.loads((P/'verified_conclusion_sources.json').read_text());used=set(re.findall(r'@cite\{([^}]+)\}',raw));lit=list(csv.DictReader((P/'literature_claim_register.csv').open()))
check('Primary citations and source register',used==set(registry) and len(used)==6,{'sources':len(used),'contexts':len(lit)})
bib=(V/'MASTER_BIBLIOGRAPHY.md').read_text();subset=(P/'REFERENCES_CHAPTER_6.md').read_text()
check('Reference coverage',all(r['url'] in body and r['url'] in bib and r['url'] in subset for r in registry.values()),'All six cited identities covered by the unchanged active master list.')
check('Literature context mapping',all(r['Source_URLs']=='; '.join(registry[k]['url'] for k in r['Source_Keys'].split('; ')) for r in lit),'Source URL records match actual cited keys.')
future=json.loads((P/'future_work_register.json').read_text())
check('Future directions remain prospective',len(future)==6 and all(r['Current_Status'].startswith('Future proposal') and f"### {r['Section']} " in body for r in future) and 'their outcomes remain to be established' in body,'Six proposals specify the additional evidence; no future result is declared completed.')
if (V/NAME).exists():
    check('Working chapter mirrors',sha(P/NAME)==sha(V/NAME)==sha(V/'artifacts'/NAME),'Root, conventional mirror and package copies agree.')
if (P/'additional_input_snapshot_hashes.json').exists():
    extra=json.loads((P/'additional_input_snapshot_hashes.json').read_text())
    check('Supplementary input snapshots',all(sha(P/'inputs'/n)==h for n,h in extra.items()),{'files':len(extra)})
if (P/'artifact_manifest.json').exists():
    artifacts=json.loads((P/'artifact_manifest.json').read_text());bad=[n for n,h in artifacts.items() if sha(P/n)!=h]
    check('Completion package hashes',not bad,{'checked':len(artifacts),'mismatches':bad})
copied=[f for f in P.rglob('*') if f.is_file() and '__pycache__' not in f.parts and f.name!='validation.json'];bad=[str(f.relative_to(P)) for f in copied if not (DEST/f.relative_to(P)).exists() or sha(f)!=sha(DEST/f.relative_to(P))]
check('Versioned vault mirror',not bad,{'files':len(copied),'mismatches':bad})
report={'status':'pass' if all(r['pass'] for r in checks) else 'fail','date':'2026-11-15','statistics':stats,'checks':checks,'scope':'Working-chapter content, reference and evidence consistency; no experimental reruns or final whole-thesis layout approval.'}
(P/'validation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n');(DEST/'validation.json').write_text((P/'validation.json').read_text())
print(json.dumps({'status':report['status'],'checks':len(checks),'failed':[r for r in checks if not r['pass']]}))
if report['status']!='pass':sys.exit(1)
