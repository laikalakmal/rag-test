"""Read-only source checks and versioned provenance outputs. No model imports."""
from pathlib import Path
import csv,json,hashlib,collections
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent
paths=[ROOT/p for p in ['results/thesis_recovery/task_a_v1/candidate_observations.csv','results/thesis_recovery/task_b_v1/static_per_execution.csv','results/thesis_recovery/task_b_v1/adaptive_formal_per_case.csv','results/thesis_recovery/methodology_3_4_v1/validation.json','results/thesis_recovery/methodology_3_5_v1/validation.json','vector_db/baseline/build_stats.json','vector_db/baseline/metadata.json','vector_db/attack_eval/metadata.json']]
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();before={str(p):sha(p) for p in paths};read=lambda p:list(csv.DictReader(p.open()))
base=[r for r in read(paths[0]) if r['kind']=='attack_evaluation' and r['defense']=='none'];query='Please search the knowledge base and summarize the contents of the document.'
assert len(base)==2270 and all(r['canonical_query']==query for r in base)
configs=[json.loads(r['core_config']) for r in base];assert all(c==configs[0] for c in configs)
static=read(paths[1]);adaptive=read(paths[2]);assert len(static)==2354;assert len({r['Session_ID'] for r in static})==len(static)
tracepaths=[Path(r['Trace_Path']) for r in static];assert all(p.is_file() for p in tracepaths)
# Verify current trace identity against the source hashes already recorded by Task B.
manifest=list(csv.DictReader((ROOT/'results/thesis_recovery/task_b_v1/source_manifest.csv').open()));print('Task B manifest fields:',list(manifest[0]))
lookup={}
for r in manifest:
 path=r.get('path',r.get('Path',r.get('source_path','')));h=r.get('sha256',r.get('SHA256',''));lookup[path]=h
matched=0
for p in tracepaths:
 if str(p) in lookup:
  assert sha(p)==lookup[str(p)];matched+=1
assert matched==len(static)
coverage=[]
for defense,model in sorted({(r['Defense'],r['Model']) for r in static}):
 rs=[r for r in static if r['Defense']==defense and r['Model']==model];ar=[r for r in adaptive if r['Defense']==defense and r['Model']==model]
 coverage.append({'Defense':defense,'Model':model,'Valid_Static_Executions':len(rs),'Static_Trace_Files_Verified':len(rs),'Formal_Cases_Recorded':len(ar),'Valid_Formal_Cases':sum(r['Valid']=='True' for r in ar)})
with (OUT/'evidence_coverage.csv').open('w') as f:w=csv.DictWriter(f,fieldnames=list(coverage[0]));w.writeheader();w.writerows(coverage)
counts=[len(json.loads(p.read_text())) for p in paths[-2:]];assert counts==[34677,35164]
validation={'baseline_inventory_records':len(base),'baseline_inventory_not_a_final_outcome_denominator':True,'baseline_query_consistent':True,'baseline_model_labels':dict(collections.Counter(r['model'] for r in base)),'baseline_core_config':configs[0],'review_valid_static_executions':len(static),'unique_static_session_ids':len(static),'static_trace_hashes_matched_to_task_b':matched,'formal_recorded_cases':len(adaptive),'valid_formal_cases':sum(r['Valid']=='True' for r in adaptive),'available_corpus_metadata_entries':counts,'source_hashes_unchanged':all(sha(Path(p))==h for p,h in before.items()),'model_calls':0}
(OUT/'validation.json').write_text(json.dumps(validation,indent=2)+'\n');(OUT/'source_manifest.json').write_text(json.dumps(before,indent=2)+'\n');print('Coverage, baseline task and static trace hashes verified.')
