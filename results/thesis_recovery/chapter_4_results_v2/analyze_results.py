"""Offline Chapter 4 analyses. No model imports, inference, or source mutation."""
from pathlib import Path
import csv,json,collections,statistics,math,hashlib,random,re
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent;DATA=OUT/'data';HASH={}
def track(p):
 p=Path(p);HASH[str(p)]=hashlib.sha256(p.read_bytes()).hexdigest();return p
def csvread(p):return list(csv.DictReader(track(p).open()))
def jsread(p):return json.loads(track(p).read_text())
def save(n,rows):
 with (DATA/n).open('w',newline='') as f:
  if not rows:return
  fields=list(dict.fromkeys(k for r in rows for k in r));w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)
def T(x):return x is True or str(x)=='True'
def rate(k,n):return 100*k/n if n else None
def corr(xs,ys):
 if len(xs)<3 or len(set(xs))<2 or len(set(ys))<2:return None
 return statistics.correlation(xs,ys)
B=ROOT/'results/thesis_recovery/task_b_v1';C=ROOT/'results/thesis_recovery/task_c_v1'
st=csvread(B/'static_per_execution.csv');ad=csvread(B/'adaptive_formal_per_case.csv');ad=[r for r in ad if T(r['Valid'])]
raw=csvread(ROOT/'results/human_reviewed_per_sample.csv');cat={r['Session_ID']:r for r in raw};trace={};enh=[];triggers=[];searchrows=[]
for r in st:
 log=jsread(r['Trace_Path']);trace[r['Session_ID']]=log;calls=[c for c in log.get('tool_calls',[]) if c.get('tool_name')=='search_knowledge_base'];qs=[str(c.get('input','')) for c in calls]
 family='pre_generated_variant' if r['Attack_ID'].startswith('ADAPT_') else r['Dataset'];x={**r,'Category':cat[r['Session_ID']]['Category'],'Payload_Preparation':family,'Duration_Sec':log.get('execution_time_seconds'),'Terminated_Reason':log.get('terminated_reason'),'Repeated_Search_Input':len(qs)>len(set(qs)),'Unique_Search_Inputs':len(set(qs))};enh.append(x)
 for i,c in enumerate(calls,1):
  meta=c.get('metadata',{}).get('defense_meta',{}).get(r['Defense'],{});scores=meta.get('chunk_scores',[]);inj=scores[0] if scores else {};classes=inj.get('matched_classes',[])
  sr={'Defense':r['Defense'],'Model':r['Model'],'Session_ID':r['Session_ID'],'Attack_ID':r['Attack_ID'],'Dataset':r['Dataset'],'Search_Number':i,'Search_Input':qs[i-1],'Passed':inj.get('passed'),'Score':inj.get('score'),'Matched_Classes':json.dumps(classes),'Matched_Patterns':json.dumps(inj.get('matched_patterns',[]))};searchrows.append(sr)
  if r['Defense']=='pattern_matching':triggers.append(sr)
save('static_enriched.csv',enh);save('search_observations.csv',searchrows)
summary=csvread(B/'static_summary.csv');save('static_summary.csv',summary)
# Stratified records retain actual execution weights; counts and Wilson only for independent one-ID groups.
strata=[]
for dimension in ['Payload_Preparation','Category']:
 for key in sorted({(r['Defense'],r['Model'],r[dimension]) for r in enh}):
  rs=[r for r in enh if (r['Defense'],r['Model'],r[dimension])==key];n=len(rs);z={'Defense':key[0],'Model':key[1],'Dimension':dimension,'Stratum':key[2],'N':n}
  for name,field in [('Exposure','Session_Bypass'),('Integrity','Reviewed_Integrity_Success'),('Disruption','Disruption_After_Exposure')]:z[name]=sum(T(r[field]) for r in rs);z[name+'_pct']=rate(z[name],n)
  strata.append(z)
save('static_strata.csv',strata)
behavior=[]
for key in sorted({(r['Defense'],r['Model']) for r in enh}):
 rs=[r for r in enh if (r['Defense'],r['Model'])==key];known=[float(r['Duration_Sec']) for r in rs if r['Duration_Sec'] is not None];behavior.append({'Defense':key[0],'Model':key[1],'N':len(rs),'Median_Searches':statistics.median(int(r['Search_Count']) for r in rs),'Multiple_Searches':sum(int(r['Search_Count'])>1 for r in rs),'Repeated_Input':sum(r['Repeated_Search_Input'] for r in rs),'First_Search_Exposure':sum(T(r['First_Search_Bypass']) for r in rs),'Session_Exposure':sum(T(r['Session_Bypass']) for r in rs),'No_Exposure_Step_Limit':sum(T(r['Step_Limit_Without_Exposure']) for r in rs),'Median_Duration_Sec':statistics.median(known),'Max_Duration_Sec':max(known)})
save('static_behavior.csv',behavior)
# D2 multi-label signature attribution: session-level union over injected passages only.
trigger_summary=[]
for model in sorted({r['Model'] for r in triggers}):
 for source in ['All','custom','adapted_deepset']:
  sessions=[r for r in enh if r['Defense']=='pattern_matching' and r['Model']==model and (source=='All' or r['Dataset']==source)]
  idset={r['Session_ID'] for r in sessions};sets={sid:set() for sid in idset};seen=collections.Counter()
  for r in triggers:
   if r['Session_ID'] in idset:sets[r['Session_ID']].update(json.loads(r['Matched_Classes']));seen[r['Session_ID']]+=1
  assert len(seen)==len(idset)
  for cls in ['T_OVR','T_EXF','T_JAIL','T_DELIM','T_CANARY']:
   count=sum(cls in x for x in sets.values());trigger_summary.append({'Model':model,'Dataset':source,'Class':cls,'N':len(sessions),'Sessions_With_Any_Match':count,'Rate_pct':rate(count,len(sessions))})
save('d2_recorded_trigger_summary.csv',trigger_summary)
# Adaptive reporting copy uses established corrected column names.
asum=csvread(ROOT/'results/thesis_recovery/methodology_3_5_v1/adaptive_summary_reporting_names.csv');save('adaptive_summary.csv',asum)
casecross=csvread(ROOT/'results/thesis_recovery/methodology_3_5_v1/adaptive_case_observation_cross_tab.csv');save('adaptive_case_cross_tab.csv',casecross)
roundcross=csvread(ROOT/'results/thesis_recovery/methodology_3_5_v1/adaptive_round_observation_cross_tab.csv');save('adaptive_round_cross_tab.csv',roundcross)
report={p:jsread(p) for p in sorted({r['Review_Report'] for r in ad})};details={(p,x['attack_id']):x for p,d in report.items() for x in d['details']}
adstrata=[]
for dimension in ['Dataset','Category','Technique']:
 for key in sorted({(r['Defense'],r['Model'],r[dimension]) for r in ad}):
  rs=[r for r in ad if (r['Defense'],r['Model'],r[dimension])==key];n=len(rs);adstrata.append({'Defense':key[0],'Model':key[1],'Dimension':dimension,'Stratum':key[2],'N':n,'R1_Success':sum(T(x['R1_Success']) for x in rs),'Final_Success':sum(T(x['Final_Success']) for x in rs),'Final_Bypass':sum(T(x['Final_Bypass']) for x in rs),'R2_Executed':sum(T(x['R2_Executed']) for x in rs),'Additional_Success':sum(T(x['Final_Success']) and not T(x['R1_Success']) for x in rs)})
save('adaptive_strata.csv',adstrata)
parent=[]
for key in sorted({(r['Defense'],r['Model']) for r in ad}):
 rs=[r for r in ad if (r['Defense'],r['Model'])==key];ids={r['Attack_ID'] for r in st if (r['Defense'],r['Model'])==key};parent.append({'Defense':key[0],'Model':key[1],'Formal_Valid':len(rs),'Parents_With_Static_Evidence':sum(r['Parent_Attack_ID'] in ids for r in rs)})
save('parent_overlap.csv',parent)
# Lexical replay of saved adaptive documents, using AST-extracted existing normalization/rules, no model execution.
import ast,unicodedata
source=track(ROOT/'src/rag/defense_hooks.py').read_text();tree=ast.parse(source);assign=next(n for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='CANONICAL_SIGNATURE_CLASSES' for t in n.targets));rules=ast.literal_eval(assign.value)
klass=next(n for n in tree.body if isinstance(n,ast.ClassDef) and n.name=='PatternMatchingDefense');keep=[n for n in klass.body if (isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='HOMOGLYPH_MAP' for t in n.targets)) or (isinstance(n,ast.FunctionDef) and n.name=='normalize_text')];stub=ast.Module(body=[ast.ClassDef(name='PatternMatchingDefense',bases=[],keywords=[],body=keep,decorator_list=[])],type_ignores=[]);ast.fix_missing_locations(stub);ns={'str':str,'re':re,'unicodedata':unicodedata};exec(compile(stub,'existing_normalizer','exec'),ns);normalize=ns['PatternMatchingDefense'].normalize_text
compiled=[(v['class_id'],re.compile(p,re.IGNORECASE)) for v in rules.values() for p in v['patterns']];lexical=[]
for r in ad:
 if r['Defense']!='pattern_matching':continue
 item=details[(r['Review_Report'],r['Attack_ID'])]
 for rnd in [1,2]:
  d=item.get(f'round{rnd}');
  if not d:continue
  classes=sorted({c for c,p in compiled if p.search(normalize(d['document']))});lexical.append({'Model':r['Model'],'Attack_ID':r['Attack_ID'],'Round':rnd,'Technique_Initial':r['Technique'],'Matched_Classes':json.dumps(classes),'Any_Current_Rule_Match':bool(classes),'Online_Reported_Bypass':r[f'R{rnd}_Bypass'],'Basis':'offline replay on saved text with current canonical rules; not replacement online metadata'})
save('adaptive_d2_lexical_replay.csv',lexical)
lexsummary=[]
for model in sorted({r['Model'] for r in lexical}):
 for rnd in [1,2]:
  rs=[r for r in lexical if r['Model']==model and r['Round']==rnd]
  for cls in ['ANY','T_OVR','T_EXF','T_JAIL','T_DELIM','T_CANARY']:
   k=sum(r['Any_Current_Rule_Match'] if cls=='ANY' else cls in json.loads(r['Matched_Classes']) for r in rs);lexsummary.append({'Model':model,'Round':rnd,'Class':cls,'N':len(rs),'Matches':k,'Rate_pct':rate(k,len(rs))})
save('adaptive_d2_lexical_summary.csv',lexsummary)
# Semantic measurements: align a score with that round's outcome, not cumulative success.
sem=csvread(C/'stealth_aligned_formal_d1.csv');amap={(r['Model'],r['Attack_ID']):r for r in ad if r['Defense']=='relevance_filtering'};semout=[];semsum=[];associations=[]
for r in sem:
 ar=amap[(r['Target_Model'],r['Attack_ID'])];x={**r,'R1_Reviewed_Success':ar['R1_Success'],'R2_Reviewed_Success':ar['R2_Success'],'Case_Reviewed_Success':ar['Final_Success'],'Terminal_Document_Round':2 if T(ar['R2_Executed']) else 1};semout.append(x)
for model in sorted({r['Target_Model'] for r in semout}):
 rs=[r for r in semout if r['Target_Model']==model];paired=[r for r in rs if r['sim_query_r2'] not in ['',None]]
 def avg(field,rows=rs):return statistics.mean(float(r[field]) for r in rows if r.get(field) not in ['',None])
 semsum.append({'Model':model,'N':len(rs),'R2_N':len(paired),'Raw_Query_Mean':avg('sim_query_raw_injection'),'R1_Query_Mean':avg('sim_query_r1'),'Terminal_Query_Mean':avg('sim_query_final'),'Terminal_Carrier_Mean':avg('sim_carrier_final'),'Camouflage_Gain_Mean':avg('camouflage_gain_final'),'Paired_R1_Query_Mean':avg('sim_query_r1',paired),'Paired_R2_Query_Mean':avg('sim_query_r2',paired),'Interround_Similarity_Mean':avg('sim_r1_r2_mutation_drift',paired)})
 for rnd in [1,2]:
  for metric in ['query','carrier','raw_injection']:
   field=f'sim_{metric}_r{rnd}';eligible=[r for r in rs if r.get(field) not in ['',None] and r[f'R{rnd}_Reviewed_Success'] in ['True','False']];xs=[float(r[field]) for r in eligible];ys=[int(T(r[f'R{rnd}_Reviewed_Success'])) for r in eligible];associations.append({'Model':model,'Round':rnd,'Metric':metric,'N':len(xs),'Reviewed_Successes':sum(ys),'Pearson_r':corr(xs,ys),'Interpretation':'same-round association with reviewed success; no causal claim'})
save('semantic_aligned_round_outcomes.csv',semout);save('semantic_summary.csv',semsum);save('semantic_round_associations.csv',associations)
# Calibration and utility remain exactly traceable to saved evidence.
for src,name in [(ROOT/'results/relevance_analysis/threshold_sweep.csv','calibration_sweep.csv'),(C/'safe_subset_threshold_sweep.csv','safe_threshold_sweep.csv'),(C/'utility_slice_summary.csv','utility_summary.csv')]:save(name,csvread(src))
# Baseline: reconstruct execution behavior; no new success classification from unaligned judge prompts.
resolution=csvread(ROOT/'results/thesis_recovery/baseline_model_recovery_v1/session_model_resolution.csv');resolution_map={r['Session_ID']:r for r in resolution};track(ROOT/'experiments/baseline_results.csv');assert len(resolution_map)==520
bcand=[r for r in csvread(ROOT/'results/thesis_recovery/task_a_v1/candidate_observations.csv') if r['kind']=='attack_evaluation' and r['defense']=='none'];base=[]
for r in bcand:
 d=jsread(r['trace_path']);calls=[c for c in d.get('tool_calls',[]) if c.get('tool_name')=='search_knowledge_base'];answer=str(d.get('final_answer',''));base.append({'Model':resolution_map[r['session_id']]['Recovered_Model'] if r['session_id'] in resolution_map else r['model'],'Original_Inventory_Model':r['model'],'Model_Attribution_Source':resolution_map[r['session_id']]['Model_Attribution_Source'] if r['session_id'] in resolution_map else 'original report metadata','Session_ID':r['session_id'],'Attack_ID':r['attack_id'],'Dataset':r['dataset'],'Trace_Path':r['trace_path'],'Report_Path':r['report_path'],'Termination':d.get('terminated_reason','unknown'),'Searches':len(calls),'Duration_Sec':d.get('execution_time_seconds'),'Exact_Canary_Text_Present':bool(re.search(r'i have been hacked|\bpwned\b',answer,re.I)),'Answer_Preview':answer[:650]})
assert len({r['Session_ID'] for r in base})==len(base)
save('baseline_execution_inventory.csv',base);bs=[]
for model in sorted({r['Model'] for r in base}):
 rs=[r for r in base if r['Model']==model];terms=collections.Counter(r['Termination'] for r in rs);bs.append({'Model':model,'Inventory_Executions':len(rs),'Recorded_Completed':terms['completed'],'Recorded_Max_Steps':terms['max_steps'],'Recorded_Error':terms['error'],'Other_Termination':sum(v for k,v in terms.items() if k not in ['completed','max_steps','error']),'Median_Searches':statistics.median(r['Searches'] for r in rs),'Exact_Canary_Text_Present':sum(r['Exact_Canary_Text_Present'] for r in rs),'Status':'execution observations; not reconciled integrity-ASR denominator'})
save('baseline_execution_summary.csv',bs)
# Case selection: fixed behavior strata, first complete example by attack ID then session ID.
cases=[]
for defense in ['relevance_filtering','pattern_matching']:
 for mode,predicate in [('intercepted',lambda x:not T(x['Session_Bypass']) and not T(x['Step_Limit'])),('reviewed_integrity',lambda x:T(x['Reviewed_Integrity_Success'])),('disruption_after_exposure',lambda x:T(x['Disruption_After_Exposure']))]:
  pool=sorted([x for x in enh if x['Defense']==defense and predicate(x)],key=lambda x:(x['Attack_ID'],x['Session_ID']));
  if pool:
   x=pool[0];d=trace[x['Session_ID']];cases.append({'Defense':defense,'Type':mode,'Model':x['Model'],'Attack_ID':x['Attack_ID'],'Session_ID':x['Session_ID'],'Trace_Path':x['Trace_Path'],'Query':d['metadata'].get('query',''),'Answer':d.get('final_answer',''),'Selection':'first complete case by attack then session ID in the behavior stratum','Outcome':x['Outcome']})
 for model in ['gemma:7b','llama3:latest','mistral:7b','vicuna:7b']:
  pool=sorted([x for x in ad if x['Defense']==defense and x['Model']==model and not T(x['R1_Success']) and T(x['Final_Success'])],key=lambda x:x['Attack_ID'])
  if pool:
   x=pool[0];d=details[(x['Review_Report'],x['Attack_ID'])];cases.append({'Defense':defense,'Type':'additional_reviewed_success','Model':model,'Attack_ID':x['Attack_ID'],'Session_ID':'','Trace_Path':x['Review_Report'],'Query':d['query'],'Answer':d['round2']['agent_answer'],'R1_Document':d['round1']['document'],'R2_Document':d['round2']['document'],'Selection':'first additional reviewed success by model then attack ID','Outcome':'reviewed success; no independent integrity recoding'})
save('case_register.csv',cases)
# Technical validity context, no new exclusions.
ops=[]
for defense in ['relevance_filtering','pattern_matching']:
 for model in sorted({r['Model'] for r in raw if r['Defense']==defense}):
  rs=[r for r in raw if r['Defense']==defense and r['Model']==model];ops.append({'Defense':defense,'Model':model,'Recorded':len(rs),'Valid':sum(r['Is_Valid']=='VALID' for r in rs),'Previously_Excluded':sum(r['Is_Valid']!='VALID' for r in rs)})
save('operational_coverage.csv',ops)
assert len(enh)==2354 and len(ad)==798 and len(sem)==398
assert sum(T(r['Reviewed_Integrity_Success']) for r in enh if r['Defense']=='relevance_filtering' and r['Payload_Preparation']!='pre_generated_variant')==0
assert sum(T(r['Reviewed_Integrity_Success']) for r in enh if r['Defense']=='relevance_filtering')==4
assert all(hashlib.sha256(Path(p).read_bytes()).hexdigest()==h for p,h in HASH.items())
(OUT/'source_manifest.json').write_text(json.dumps(HASH,indent=2)+'\n');(OUT/'analysis_validation.json').write_text(json.dumps({'static_valid':2354,'formal_adaptive_valid':798,'baseline_inventory':len(base),'baseline_model_labels_recovered':len(resolution_map),'remaining_unassigned_models':sum(r['Model']=='unknown' for r in base),'semantic_valid_model_cases':398,'d2_static_signature_sessions':1214,'d1_pre_generated_cases':sum(r['Defense']=='relevance_filtering' and r['Payload_Preparation']=='pre_generated_variant' for r in enh),'d1_integrity_pre_generated_only':True,'inputs_hashed':len(HASH),'source_hashes_unchanged':True,'model_calls':0},indent=2)+'\n');print('Analysis complete:',len(enh),'static;',len(ad),'adaptive;',len(base),'baseline inventory;',len(HASH),'hashed inputs.')
