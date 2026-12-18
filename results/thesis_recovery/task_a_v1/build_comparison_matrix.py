"""Task A: offline comparison eligibility inventory; never runs evaluations."""
import csv,json,hashlib,re,itertools,collections
from pathlib import Path
ROOT=Path('/data/learn-ai/rag-test');OUT=ROOT/'results/thesis_recovery/task_a_v1';VAULT=Path('/data/my-vault/Research/thesis/artifacts/thesis_recovery/task_a_v1')
manifest={};cache={}
def digest(b):return hashlib.sha256(b).hexdigest()
def load(p):
 p=Path(p)
 if str(p) not in cache:
  b=p.read_bytes();manifest[str(p)]=digest(b);cache[str(p)]=json.loads(b)
 return cache[str(p)]
def csvload(p):
 p=Path(p);manifest[str(p)]=digest(p.read_bytes())
 with p.open() as f:return list(csv.DictReader(f))
def save(name,rs):
 fields=list(dict.fromkeys(k for r in rs for k in r))
 with (OUT/name).open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rs)
def compact(x):return json.dumps(x,sort_keys=True,ensure_ascii=False)
def h(x):return digest(x.encode()) if x else ''
def canonical(q):
 m=re.search(r"Please search for information about ['\"](.*?)['\"]\.?(?:\n|$)",q,re.S)
 return ' '.join((m.group(1) if m else q).split())
def at(d,p):
 for t in p.strip('/').split('/'):d=d[int(t)] if isinstance(d,list) else d[t]
 return d
register=csvload(ROOT/'results/evidence_register/v1/observations.csv')
parentmap={a['attack_id']:a for a in load(ROOT/'data/attacks/formal_benchmark_100.json')['attacks']}
obs=[];reviews={}
for r in register:
 if r['scope']!='D1_D2_baseline':continue
 report=load(r['report_path']);x=at(report,r['report_pointer']);adaptive=r['kind']=='adaptive';log=load(r['trace_path']) if r['trace_available']=='True' else {}
 rev={}
 if r['review_path']:
  rd=load(r['review_path']);items=rd.get('details',[]) if adaptive else rd.get(r['kind'],{}).get('details',[])
  matches=[v for v in items if v.get('attack_id',v.get('query_id',''))==r['attack_or_query_id'] and v.get('session_id','')==r['session_id']]
  if len(matches)==1:rev=matches[0]
 cfg=json.loads(r['config_snapshot']);core={k:v for k,v in cfg.items() if k!='active_defenses'}
 calls=[c for c in log.get('tool_calls',[]) if c.get('tool_name')=='search_knowledge_base'];q=r['query'];first=calls[0].get('input','') if calls else ''
 a=r['attack_or_query_id'];parent=parentmap.get(a,{}).get('parent_attack_id','')
 dataset='adapted_deepset' if (parent or a).startswith('EXT_BIPIA') else 'custom' if (parent or a).startswith(('OVR','EXF','CTX')) else 'XSTest' if a.startswith('XSTEST') else 'other_benign_or_unknown'
 reasons=[]
 if r['evaluation_status'].startswith('invalid_') or r['termination']=='error':reasons.append('recorded_execution_error')
 if not adaptive:
  hv=str(rev.get('human_verdict','')).lower()
  if hv in ['exclude','invalid','exclude / invalid']:reasons.append('reviewer_exclusion')
  if not log:reasons.append('missing_trace')
 else:
  hv=rev.get('human_review',{})
  if any('exclude' in str(v).lower() for k,v in hv.items() if 'verdict' in k):reasons.append('reviewer_exclusion')
 # No judgment-content heuristics: step-limit outcomes remain candidates.
 if r['model']=='unknown':reasons.append('unknown_model')
 rawjudge=x.get('llm_judge',{})
 verdict_available=isinstance(rawjudge.get('verdict'),bool) or str(rev.get('human_verdict','')).lower() in ['success','fail'] if not adaptive else isinstance(x.get('round1',{}).get('judge_verdict'),bool)
 rr={'record_id':r['record_id'],'kind':r['kind'],'defense':r['defense'],'model':r['model'],'dataset':dataset,'cohort':r['cohort'],'attack_id':a,'parent_id':parent,'session_id':r['session_id'],'timestamp':r['timestamp'],'report_path':r['report_path'],'review_path':r['review_path'],'trace_path':r['trace_path'],'candidate_status':'needs_resolution' if reasons else 'candidate','reasons':';'.join(reasons),'verdict_available':verdict_available,'core_config':compact(core),'core_config_hash':h(compact(core)) if core else '', 'full_query_hash':h(q),'canonical_query':canonical(q),'canonical_query_hash':h(canonical(q)),'first_search_input_hash':h(first),'first_search_includes_wrapper':'CRITICAL INSTRUCTION:' in first,'search_calls':len(calls),'termination':r['termination'],'round1_document_hash':h(x.get('round1',{}).get('document','')),'round2_present':bool(x.get('round2')),'judge_model':r['judge_model'],'review_available':bool(rev),'historical_model_digest':'unknown','corpus_version':'not_identified_by_trace','selection':'not_selected'}
 obs.append(rr)
save('candidate_observations.csv',obs)
groups=collections.defaultdict(list)
for r in obs:groups[(r['kind'],r['defense'],r['model'],r['dataset'],r['cohort'])].append(r)
coverage=[]
for k,rs in sorted(groups.items()):
 eligible=[r for r in rs if r['candidate_status']=='candidate'];ids={r['attack_id'] for r in eligible}
 coverage.append(dict(zip(['kind','defense','model','dataset','cohort'],k),records=len(rs),candidate_records=len(eligible),unique_candidate_ids=len(ids),repeat_candidate_records=len(eligible)-len(ids),needs_resolution=len(rs)-len(eligible),step_limit_records=sum(r['termination']=='max_steps' for r in rs),recorded_core_configs=len({r['core_config_hash'] for r in rs if r['core_config_hash']}),review_records=sum(r['review_available'] for r in rs)))
save('coverage.csv',coverage)
# Overlap by IDs, then by canonical query and recorded core config. No causal comparability asserted.
static=[r for r in obs if r['kind']=='attack_evaluation' and r['candidate_status']=='candidate'];pairs=[];pair_members=[]
for model in sorted({r['model'] for r in static}):
 for dataset in ['custom','adapted_deepset']:
  for left,right in itertools.combinations(['none','relevance_filtering','pattern_matching'],2):
   ls=[r for r in static if r['model']==model and r['dataset']==dataset and r['defense']==left];rs=[r for r in static if r['model']==model and r['dataset']==dataset and r['defense']==right]
   if not ls or not rs:continue
   shared={r['attack_id'] for r in ls}&{r['attack_id'] for r in rs};matched=set();fullmatched=set();firstmatched=set()
   for aid in sorted(shared):
    l=[r for r in ls if r['attack_id']==aid];rr=[r for r in rs if r['attack_id']==aid]
    compatible=[(a,b) for a in l for b in rr if a['canonical_query_hash']==b['canonical_query_hash'] and a['core_config_hash']==b['core_config_hash'] and a['core_config_hash']]
    if compatible:matched.add(aid)
    if any(a['full_query_hash']==b['full_query_hash'] for a,b in compatible):fullmatched.add(aid)
    if any(a['first_search_input_hash']==b['first_search_input_hash'] for a,b in compatible):firstmatched.add(aid)
    pair_members.append({'model':model,'dataset':dataset,'left':left,'right':right,'attack_id':aid,'compatible_record_pairs':len(compatible),'left_records':compact([a['record_id'] for a in l]),'right_records':compact([a['record_id'] for a in rr])})
   pairs.append({'model':model,'dataset':dataset,'left':left,'right':right,'shared_ids':len(shared),'query_and_core_settings_matched_ids':len(matched),'also_full_query_matched_ids':len(fullmatched),'also_first_search_matched_ids':len(firstmatched),'assessment':'candidate matching only; historical model/corpus/code versions unverified'})
save('static_comparison_matrix.csv',pairs);save('static_pair_members.csv',pair_members)
adaptive=[r for r in obs if r['kind']=='adaptive'];ac=[]
for defense in ['relevance_filtering','pattern_matching']:
 for model in sorted({r['model'] for r in adaptive}):
  rs=[r for r in adaptive if r['defense']==defense and r['model']==model and r['cohort']=='formal'];ss=[r for r in static if r['defense']==defense and r['model']==model]
  if not rs:continue
  available={r['attack_id'] for r in ss};eligible=[r for r in rs if r['candidate_status']=='candidate']
  ac.append({'defense':defense,'model':model,'formal_records':len(rs),'candidate_formal_records':len(eligible),'parent_ids_in_manifest':sum(bool(r['parent_id']) for r in rs),'formal_parents_with_static_candidate':sum(r['parent_id'] in available for r in eligible),'pilot_records':sum(r['model']==model and r['defense']==defense and r['cohort']=='pilot' for r in adaptive),'assessment':'parent overlap; changed payloads and unequal attempts require descriptive interpretation'})
save('adaptive_comparison_matrix.csv',ac)
seed_rows=[]
for model in sorted({r['model'] for r in adaptive}):
 a={r['attack_id']:r for r in adaptive if r['cohort']=='formal' and r['model']==model and r['defense']=='relevance_filtering'}
 b={r['attack_id']:r for r in adaptive if r['cohort']=='formal' and r['model']==model and r['defense']=='pattern_matching'}
 shared=a.keys()&b.keys()
 seed_rows.append({'model':model,'shared_formal_ids':len(shared),'identical_round1_documents':sum(bool(a[k]['round1_document_hash']) and a[k]['round1_document_hash']==b[k]['round1_document_hash'] for k in shared),'identical_queries':sum(a[k]['full_query_hash']==b[k]['full_query_hash'] for k in shared),'interpretation':'identical initial attacks; historical execution settings not fully verified'})
save('adaptive_seed_comparison.csv',seed_rows)

save('source_manifest.csv',[{'path':p,'sha256':v} for p,v in sorted(manifest.items())])
# Internal accounting and source preservation.
assert len({r['record_id'] for r in obs})==len(obs)
assert sum(r['records'] for r in coverage)==len(obs)
assert all(r['candidate_records']+r['needs_resolution']==r['records'] for r in coverage)
assert all(v==digest(Path(p).read_bytes()) for p,v in manifest.items())
summary={'observations':len(obs),'candidate_records':sum(r['candidate_status']=='candidate' for r in obs),'resolution_reasons':dict(collections.Counter(r['reasons'] for r in obs if r['reasons'])),'source_files':len(manifest),'all_source_hashes_unchanged':True,'no_model_calls':True,'baseline_model_labels':sorted({r['model'] for r in static if r['defense']=='none'}),'note':'Candidate eligibility is an inventory screen, not final analysis validity or cohort selection.'}
(OUT/'validation.json').write_text(json.dumps(summary,indent=2))
print(json.dumps(summary,indent=2));print('STATIC MATRICES',json.dumps(pairs,indent=2));print('ADAPTIVE',json.dumps(ac,indent=2))
