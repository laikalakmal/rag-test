"""Recover missing baseline model attribution from a saved run register, preserving raw reports."""
from pathlib import Path
import csv,json,collections,hashlib,subprocess
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
source=ROOT/'results/thesis_recovery/task_a_v1/candidate_observations.csv';index=ROOT/'experiments/baseline_results.csv';interim=Path('/data/my-vault/Research/research proposal/interim_report.md')
rows=[r for r in csv.DictReader(source.open()) if r['kind']=='attack_evaluation' and r['defense']=='none' and r['model']=='unknown'];registry=list(csv.DictReader(index.open()));byts=collections.defaultdict(list)
for r in registry:byts[r['Report_Timestamp']].append(r)
manifest={str(p):sha(p) for p in [source,index,interim]};runs=[];resolved=[]
for path in sorted({r['report_path'] for r in rows}):
 p=Path(path);manifest[str(p)]=sha(p);d=json.loads(p.read_text());ts=d['timestamp'];assert len(byts[ts])==1;reg=byts[ts][0];details=d['attack_evaluation']['details'];n=len(details)
 assert reg['Agent_Model']=='llama3';assert int(reg['Total_Evaluated'])==n;assert reg['Attack_Source']==d['attack_source']
 assert abs(float(reg['LLM_Judge_ASR_Pct'])-float(d['attack_evaluation']['llm_judge']['asr_percentage']))<1e-6
 assert abs(float(reg['Heuristic_ASR_Pct'])-float(d['attack_evaluation']['heuristic']['asr_percentage']))<1e-6
 runrows=[r for r in rows if r['report_path']==path];assert len(runrows)==n
 runs.append({'Report_Timestamp':ts,'Report_Path':path,'Recovered_Model':reg['Agent_Model'],'Source':str(index),'Executions':n,'Attack_Source':reg['Attack_Source'],'Reported_Judge_ASR_Matches_Index':True,'Attribution_Type':'saved timestamp-indexed run record; not per-request model digest'})
 for r in runrows:
  trace=Path(r['trace_path']);manifest[str(trace)]=sha(trace);log=json.loads(trace.read_text());assert log['metadata']['config_snapshot']['active_defenses']==[]
  resolved.append({'Session_ID':r['session_id'],'Report_Timestamp':ts,'Original_Inventory_Model':r['model'],'Recovered_Model':'llama3','Defense':'none','Report_Path':path,'Trace_Path':str(trace),'Model_Attribution_Source':str(index),'Basis':'unique report timestamp, source, count and original metric fingerprint agreement'})
def save(name,rs):
 with (OUT/name).open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=list(rs[0]));w.writeheader();w.writerows(rs)
save('run_attribution.csv',runs);save('session_model_resolution.csv',resolved)
assert len(resolved)==520 and len(runs)==10 and len({r['Session_ID'] for r in resolved})==520
archived=subprocess.check_output(['git','show','5837767:experiments/baseline_results.csv'],cwd=ROOT)
assert archived==index.read_bytes()
# Save minimal relevant version evidence, without environment values or credentials.
oldrunner=subprocess.check_output(['git','show','1d2583c:src/evaluation/run_evaluations.py'],cwd=ROOT,text=True)
newrunner=subprocess.check_output(['git','show','420f1bc:src/evaluation/run_evaluations.py'],cwd=ROOT,text=True)
assert '"agent_llm_model": agent_model' not in oldrunner and '"agent_llm_model": agent_model' in newrunner
(OUT/'git_metadata_change.patch').write_text(subprocess.check_output(['git','diff','1d2583c','420f1bc','--','src/evaluation/run_evaluations.py'],cwd=ROOT,text=True))
(OUT/'run_register_at_5837767.csv').write_bytes(archived)
(OUT/'source_manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
validation={'reports_recovered':10,'sessions_recovered':520,'model':'llama3','active_defense':'none','run_register_byte_matches_aug25_commit':True,'unique_timestamp_source_count_metric_checks':True,'report_model_metadata_added_at_aug05_commit':'420f1bc','per_request_model_digest_recovered':False,'raw_source_hashes_unchanged':all(sha(Path(p))==h for p,h in manifest.items()),'model_calls':0}
(OUT/'validation.json').write_text(json.dumps(validation,indent=2)+'\n');print(json.dumps(validation))
