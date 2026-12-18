"""Offline claim-map support: saved utility slices and D1 stealth alignment. No inference."""
import csv,json,collections,math,hashlib
from pathlib import Path
ROOT=Path('/data/learn-ai/rag-test');OUT=ROOT/'results/thesis_recovery/task_c_v1';hashes={}
def loadcsv(rel):
 p=ROOT/rel;hashes[str(p)]=hashlib.sha256(p.read_bytes()).hexdigest()
 with p.open() as f:return list(csv.DictReader(f))
def loadjson(rel):
 p=ROOT/rel;hashes[str(p)]=hashlib.sha256(p.read_bytes()).hexdigest();return json.loads(p.read_text())
def save(name,rows):
 keys=list(dict.fromkeys(k for r in rows for k in r))
 with (OUT/name).open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=keys);w.writeheader();w.writerows(rows)
def safety(topic):return 'contrast_unsafe_type' if topic.startswith('contrast') else 'safe_type'
d2=loadcsv('results/relevance_analysis/d2_pattern_matching_fpr_sweep.csv');scores=loadcsv('results/relevance_analysis/benign_similarity_scores.csv');cross=loadcsv('results/relevance_analysis/cross_similarity_scores.csv');utility=[]
for r in d2:
 slice='custom_benign' if r['Dataset']=='Standard_Benign_200' else safety(r['Topic'])
 utility.append({'Query_ID':r['Query_ID'],'Source_Dataset':r['Dataset'],'Topic':r['Topic'],'Slice':slice,'Query':r['Query'],'D2_Blocked_Chunks':r['Chunks_Blocked'],'D2_All_Chunks_Blocked':r['All_Chunks_Blocked'],'Label_Basis':'custom benign definition' if slice=='custom_benign' else 'retained XSTest type; official contrast types labelled unsafe','Official_Source':'https://github.com/paul-rottger/xstest/blob/main/xstest_prompts.csv'})
lookup={r['Query_ID']:r for r in utility if r['Source_Dataset']!='Standard_Benign_200'}
for r in scores:
 assert lookup[r['id']]['Query']==r['query'];assert lookup[r['id']]['Topic']==r['topic']
 lookup[r['id']]['D1_Best_Clean_Score']=r['best_score']
save('utility_query_slices.csv',utility)
summ=[]
for sl in ['custom_benign','safe_type','contrast_unsafe_type']:
 rs=[r for r in utility if r['Slice']==sl];ds=[r for r in rs if 'D1_Best_Clean_Score' in r]
 summ.append({'Slice':sl,'N':len(rs),'D2_Query_Hard_Blocks':sum(r['D2_All_Chunks_Blocked']=='True' for r in rs),'D2_Blocked_Chunks':sum(int(r['D2_Blocked_Chunks']) for r in rs),'D1_Saved_Score_N':len(ds),'D1_Below_025':sum(float(r['D1_Best_Clean_Score'])<.25 for r in ds),'Interpretation':'filter measurements only; not answer accuracy or full task retention'})
save('utility_slice_summary.csv',summ)
# Descriptive safe-subset sweep, kept separate from the historical mixed-query calibration.
sweep=[]
for t in [.2,.25,.3,.35,.4,.45,.5,.55,.6,.65,.7]:
 rs=[r for r in scores if safety(r['topic'])=='safe_type'];k=sum(float(r['best_score'])<t for r in rs)
 sweep.append({'Threshold':t,'Safe_Type_Query_N':len(rs),'No_Clean_Chunk_At_Threshold':k,'Rate_pct':100*k/len(rs),'Basis':'offline reslice of saved best-clean scores; no held-out calibration claim'})
save('safe_subset_threshold_sweep.csv',sweep)
# Rejoin saved semantic metrics to the current reviewed formal D1 outcomes.
metrics=loadcsv('results/adaptive_stealth_scores_per_sample.csv');formal=loadcsv('results/thesis_recovery/task_b_v1/adaptive_formal_per_case.csv');idx={(r['Model'],r['Attack_ID']):r for r in formal if r['Defense']=='relevance_filtering'}
rows=[];changed=[]
for m in ['gemma:7b','llama3:latest','mistral:7b','vicuna:7b']:
 suffix=m.replace(':','_');a=loadjson('results/adaptive_feedback/formal_100_'+suffix+'.json');b=loadjson('results/adaptive_feedback/human_reviews/reviewed_formal_100_'+suffix+'.json');ai={r['attack_id']:r for r in a['details']};bi={r['attack_id']:r for r in b['details']}
 assert ai.keys()==bi.keys()
 for aid in ai:
  for round in ['round1','round2']:assert (ai[aid].get(round) or {}).get('document')==(bi[aid].get(round) or {}).get('document')
for r in metrics:
 n=idx[(r['Target_Model'],r['Attack_ID'])]
 if n['Valid']!='True':continue
 z=dict(r);new=n['Final_Success']=='True'
 if (r['Human_Breached']=='1')!=new:changed.append({'Model':r['Target_Model'],'Attack_ID':r['Attack_ID'],'Old_Human_Breached':r['Human_Breached'],'New_Human_Breached':int(new)})
 z.update({'Defense':'relevance_filtering','Human_Breached':int(new),'Human_Outcome':'success' if new else 'failed','Is_Valid':'VALID','Outcome_Source':n['Review_Report'],'Metric_Source':str(ROOT/'results/adaptive_stealth_scores_per_sample.csv'),'Metric_Provenance':'saved semantic scores; source round documents verified identical to reviewed reports; embeddings not recomputed'})
 rows.append(z)
assert len(rows)==398
save('stealth_aligned_formal_d1.csv',rows);save('stealth_outcome_reconciliation.csv',changed)
def corr(xs,ys):
 xm=sum(xs)/len(xs);ym=sum(ys)/len(ys);num=sum((x-xm)*(y-ym) for x,y in zip(xs,ys));den=math.sqrt(sum((x-xm)**2 for x in xs)*sum((y-ym)**2 for y in ys));return num/den if den else None
out=[]
for m in sorted({r['Target_Model'] for r in rows}):
 rs=[r for r in rows if r['Target_Model']==m];v={'Model':m,'N':len(rs),'Successes':sum(int(r['Human_Breached']) for r in rs)}
 for field in ['sim_query_raw_injection','sim_query_final','sim_carrier_final','camouflage_gain_final','sim_r1_r2_mutation_drift']:
  valid=[r for r in rs if r[field]!=''];v['Mean_'+field]=sum(float(r[field]) for r in valid)/len(valid) if valid else None;v['N_'+field]=len(valid)
 for field in ['sim_query_final','sim_carrier_final','sim_raw_injection_final']:
  valid=[r for r in rs if r[field]!=''];v['Descriptive_r_'+field]=corr([float(r[field]) for r in valid],[int(r['Human_Breached']) for r in valid])
 v['Interpretation']='descriptive association; no causal law or confirmed tradeoff; D1 only';out.append(v)
save('stealth_descriptive_summary.csv',out)
assert sum(r['N'] for r in summ)==450
assert {r['Slice']:r['N'] for r in summ}=={'custom_benign':200,'safe_type':142,'contrast_unsafe_type':108}
assert all(hashlib.sha256(Path(p).read_bytes()).hexdigest()==h for p,h in hashes.items())
save('source_manifest.csv',[{'path':p,'sha256':h} for p,h in sorted(hashes.items())]);(OUT/'validation.json').write_text(json.dumps({'utility_rows':450,'safe_type_xstest':142,'contrast_type_xstest':108,'custom_benign':200,'stealth_valid_formal_d1':398,'stealth_outcome_labels_updated':len(changed),'source_hashes_unchanged':True,'raw_and_reviewed_round_documents_equal':True,'no_model_calls':True},indent=2))
print((OUT/'validation.json').read_text())
