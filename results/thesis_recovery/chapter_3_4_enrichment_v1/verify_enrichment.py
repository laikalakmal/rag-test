"""EN-20: reconcile evidence, manuscript structure, sources and exports."""
from pathlib import Path
import csv,json,re,hashlib,math,sys
from manage_work import P,ROOT,V,DEST,mark
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
read=lambda n:list(csv.DictReader((P/'data'/n).open()))
st=read('static_enriched.csv');assert len(st)==2354 and len({r['Session_ID'] for r in st})==2354
summ=read('static_summary.csv')
for r in summ:
    pool=[s for s in st if s['Defense']==r['Defense'] and s['Model']==r['Model'] and (r['Dataset']=='All' or s['Dataset']==r['Dataset'])]
    assert len(pool)==int(r['Valid_Executions'])
    for field,col in [('Session_Bypass','Bypass_Count'),('Reviewed_Integrity_Success','Integrity_Count'),('Disruption_After_Exposure','Disruption_Count')]:assert sum(s[field]=='True' for s in pool)==int(r[col])
for r in read('conditional_static_outcomes.csv'):
    assert int(r['I'])+int(r['D'])+int(r['Neither'])==int(r['E'])
    assert math.isclose(float(r['Integrity_Given_Exposure_pct']),100*int(r['I'])/int(r['E']))
    assert math.isclose(float(r['Disruption_Given_Exposure_pct']),100*int(r['D'])/int(r['E']))
ad=read('adaptive_summary.csv');assert sum(int(r['Valid_Cases']) for r in ad if r['Dataset']=='All')==798
prep=read('f1_prepared_inventory.csv');assert len(prep)==35 and sum(r['Integrity']=='True' for r in prep)==4
assert all(float(r['First_Search_Score'])>=float(r['Threshold']) for r in prep)
timeline=read('later_exposure_searches.csv');assert len({r['Session_ID'] for r in timeline})==4
for sid in {r['Session_ID'] for r in timeline}:
    seq=[r for r in timeline if r['Session_ID']==sid];assert seq[0]['Passed']=='False' and any(r['Passed']=='True' for r in seq)
    r,=[s for s in st if s['Session_ID']==sid];assert r['Reviewed_Integrity_Success']=='False' and r['Terminated_Reason']=='completed'
    assert all((float(x['Score'])>=float(x['Threshold']))==(x['Passed']=='True') for x in seq)
lex=read('lexical_round_checks.csv');assert len(lex)==784
assert all((not json.loads(r['Classes']))==(r['Bypass']=='True') for r in lex)
pair=read('paired_lexical_changes.csv')
assert not any(r['Override_Removed']=='True' and r['R2_Success']=='True' for r in pair)
successful_removed=[r for r in pair if r['Any_Removed']=='True' and r['R2_Success']=='True']
assert {(r['Model'],r['Attack_ID']) for r in successful_removed}=={('mistral:7b','ADAPT_OVR_014_T2'),('gemma:7b','ADAPT_OVR_012_T3')}
assert all(json.loads(r['R1_Classes'])==['T_JAIL'] for r in successful_removed)
base=read('baseline_execution_summary.csv');assert sum(int(r['Inventory_Executions']) for r in base)==2270
assert next(int(r['Inventory_Executions']) for r in base if r['Model']=='llama3')==620
# Original experimental evidence and targeted sources remain unchanged.
upstream=ROOT/'results/thesis_recovery/chapter_4_results_v2/source_manifest.json'
sources=json.loads(upstream.read_text());sources.update(json.loads((P/'evidence_source_manifest.json').read_text()))
failures=[p for p,h in sources.items() if sha(p)!=h]
assert not failures,failures[:10]
for path,h in json.loads((P/'input_snapshot_hashes.json').read_text()).items():assert sha(P/'inputs'/Path(path).name)==h
chapters={3:(P/'CHAPTER_3_METHODOLOGY.md').read_text(),4:(P/'CHAPTER_4_RESULTS.md').read_text()}
checks={}
for chapter,body in chapters.items():
    figures=re.findall(r'^\*Figure '+str(chapter)+r'\.(\d+)\.',body,re.M)
    tables=re.findall(r'^\*Table '+str(chapter)+r'\.(\d+)\.',body,re.M)
    want_figs=4 if chapter==3 else 13;want_tables=8 if chapter==3 else 15
    assert figures==[str(n) for n in range(1,want_figs+1)],figures
    assert tables==[str(n) for n in range(1,want_tables+1)],tables
    heads=re.findall(r'^### (\d+\.\d+\.\d+) ',body,re.M);assert len(heads)==len(set(heads))==(41 if chapter==3 else 23)
    assert len(re.findall(r'^## '+str(chapter)+r'\.\d+ ',body,re.M))==(7 if chapter==3 else 6)
    assert len(body.split())>len((P/'inputs'/('CHAPTER_3_METHODOLOGY.md' if chapter==3 else 'CHAPTER_4_RESULTS.md')).read_text().split())
    for target in re.findall(r'!\[[^\]]*\]\(([^)]+)\)',body):
        name=Path(target).name
        assert (P/'figures'/name).is_file()
        for ext in ['png','pdf','svg']:assert (P/'figures'/(Path(name).stem+'.'+ext)).is_file()
    checks[str(chapter)]={'words':len(body.split()),'subsections':len(heads),'tables':len(tables),'figures':len(figures)}
assert '620-session Llama 3 baseline inventory' in chapters[3]
assert 'A report whose model identity cannot be recovered' not in chapters[3]
assert '## References' in chapters[3]
assert chapters[3].index('Python Software Foundation. (n.d.-a). *re')<chapters[3].index('Python Software Foundation. (n.d.-b). *unicodedata')
assert '### 4.4.5 Lexical changes' in chapters[4]
assert 'no second-round reviewed success is recorded' in chapters[4]
assert sha(P/'research_question_map.csv')==sha(ROOT/'results/thesis_recovery/chapter_4_results_v2/research_question_map.csv')
assert len(list(csv.DictReader((P/'research_question_map.csv').open())))==6
for name in ['CHAPTER_3_METHODOLOGY.md','CHAPTER_4_RESULTS.md','APPENDIX_CHAPTER_3_REPRODUCIBILITY.md','APPENDIX_CHAPTER_4_RESULTS.md']:
    assert sha(P/name)==sha(V/name)==sha(V/'artifacts'/name)
    text=(P/name).read_text()
    for target in re.findall(r'\]\((/[^)]+)\)',text):
        if str(DEST) in target:
            local=P/Path(target).relative_to(DEST)
            assert local.exists(),local
        else:assert Path(target).exists(),target
validation={'status':'passed','tasks_before_final_mark':len(json.loads((P/'progress.json').read_text())),'source_hashes_unchanged':len(sources),'static_executions_reconciled':2354,'formal_adaptive_cases':798,'prepared_cases_checked':35,'prepared_integrity_cases':4,'later_exposure_sessions_checked':4,'d2_round_replay_agreement':784,'paired_successful_any_signature_removals':2,'paired_successful_override_removals':0,'baseline_sessions':2270,'llama3_baseline_sessions':620,'six_RQs_unchanged':True,'chapters':checks,'working_and_conventional_mirrors_match':True,'new_model_calls':0,'new_embedding_computations':0,'new_evaluations':0,'layout_scope':'plot-level previews inspected; final thesis Word/PDF pagination remains separate'}
(P/'validation.json').write_text(json.dumps(validation,indent=2)+'\n')
mark('EN-20','All affected counts, source hashes, case pairings, RQ map, captions, local links and chapter mirrors pass; no outcomes or experimental populations changed.',['validation.json','evidence_validation.json','progress.json'])
print(json.dumps(validation))
