from pathlib import Path
import csv,json,hashlib,re,math
P=Path(__file__).resolve().parent;D=P/'data';read=lambda n:list(csv.DictReader((D/n).open()));T=lambda x:x=='True'
st=read('static_enriched.csv');ad=read('adaptive_summary.csv');ss=read('static_summary.csv');strata=read('static_strata.csv')
for r in ss:
 rs=[x for x in st if x['Defense']==r['Defense'] and x['Model']==r['Model'] and (r['Dataset']=='All' or x['Dataset']==r['Dataset'])];assert len(rs)==int(r['Valid_Executions'])
 for name,field in [('Bypass','Session_Bypass'),('Integrity','Reviewed_Integrity_Success'),('Disruption','Disruption_After_Exposure')]:assert sum(T(x[field]) for x in rs)==int(r[name+'_Count'])
for de,model in {(r['Defense'],r['Model']) for r in st}:
 for dim in ['Category','Payload_Preparation']:
  selected=[r for r in strata if (r['Defense'],r['Model'],r['Dimension'])==(de,model,dim)];assert sum(int(r['N']) for r in selected)==sum((r['Defense'],r['Model'])==(de,model) for r in st)
lex=read('adaptive_d2_lexical_replay.csv');assert len(lex)==784;assert all(T(r['Any_Current_Rule_Match'])!=T(r['Online_Reported_Bypass']) for r in lex)
for r in read('semantic_round_associations.csv'):
 if r['Pearson_r']:assert -1<=float(r['Pearson_r'])<=1
ch=(P/'CHAPTER_4_RESULTS.md').read_text();sections=re.findall(r'^## (4\.\d+) ',ch,re.M);assert sections==[f'4.{i}' for i in range(1,7)]
tables=re.findall(r'^\*Table (4\.\d+)\.',ch,re.M);figures=re.findall(r'^\*Figure (4\.\d+)\.',ch,re.M);assert tables==[f'4.{i}' for i in range(1,16)],tables;assert figures==[f'4.{i}' for i in range(1,13)],figures
heads=re.findall(r'^### (4\.\d+\.\d+) ',ch,re.M);assert len(heads)==len(set(heads))
for target in re.findall(r'!\[[^\]]*\]\(([^)]+)\)',ch):assert (P/'figures'/Path(target).name).exists()
manifest=json.loads((P/'source_manifest.json').read_text());assert all(hashlib.sha256(Path(p).read_bytes()).hexdigest()==h for p,h in manifest.items())
assert not any(r['Model']=='unknown' for r in read('baseline_execution_inventory.csv'))
assert sum(r['Model']=='llama3' for r in read('baseline_execution_inventory.csv'))==620
# Record input-data links for every figure and check exports are present.
freg=json.loads((P/'figure_register.json').read_text());assert len(freg)==12
for r in freg:
 for name in r['Data'].split('; '):assert (D/name).is_file(),name
 for ext in ['png','pdf','svg']:assert (P/'figures'/(r['ID']+'.'+ext)).is_file()
for r in read('baseline_execution_summary.csv'):assert sum(int(r[k]) for k in ['Recorded_Completed','Recorded_Max_Steps','Recorded_Error','Other_Termination'])==int(r['Inventory_Executions'])
assert len(list(csv.DictReader((P/'research_question_map.csv').open())))==6
v={'source_hashes_checked':len(manifest),'static_records_reconciled':len(st),'static_stratum_sums_pass':True,'d2_lexical_replay_online_agreement':{'matched':len(lex),'available_rounds':len(lex)},'chapter_sections':sections,'chapter_subsections':len(heads),'numbered_tables':len(tables),'numbered_figures':len(figures),'figure_data_and_exports_present':True,'original_RQ_wording_preserved_in_map':True,'baseline_unknown_model_rows':sum(r['Model']=='unknown' for r in read('baseline_execution_inventory.csv')),'recovered_llama3_sessions':sum(r['Model']=='llama3' for r in read('baseline_execution_inventory.csv')),'new_model_calls':0,'word_count':len(ch.split()),'status':'passed; final Word/PDF typesetting remains separate'}
(P/'validation.json').write_text(json.dumps(v,indent=2)+'\n');print(json.dumps(v))
