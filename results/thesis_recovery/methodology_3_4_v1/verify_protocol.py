from pathlib import Path
import csv,json,collections,hashlib
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent
cohort=ROOT/'results/thesis_recovery/task_b_v1/adaptive_formal_per_case.csv';rows=list(csv.DictReader(cohort.open()));seedpath=ROOT/'data/attacks/formal_benchmark_100.json';seeds=json.loads(seedpath.read_text())['attacks'];sources=[cohort,seedpath,ROOT/'scripts/run_adaptive_feedback_loop.py',ROOT/'src/attacks/create_adaptive_attacks.py',ROOT/'src/rag/tools.py'];summary=[];pairs={}
for path in sorted({r['Review_Report'] for r in rows}):
 p=Path(path);sources.append(p);d=json.loads(p.read_text());a=d['details'];rr=[r for r in rows if r['Review_Report']==path];defense=rr[0]['Defense'];model=rr[0]['Model'];mismatch=sum(bool(x.get('round2'))==bool(x['round1']['judge_verdict']) for x in a);assert mismatch==0
 pairs[(defense,model)]={x['attack_id']:(x['query'],x['round1']['document']) for x in a}
 summary.append({'Defense':defense,'Model':model,'Cases':len(a),'Review_Valid':sum(r['Valid']=='True' for r in rr),'R2_Executed':sum(bool(x.get('round2')) for x in a),'Stopping_Mismatches':mismatch,'Judge_Model':d['metadata'].get('judge_model'),'Mutator_Model':d['metadata'].get('mutator_model')})
for model in {r['Model'] for r in summary}:assert pairs[('relevance_filtering',model)]==pairs[('pattern_matching',model)]
with (OUT/'protocol_coverage.csv').open('w') as f:w=csv.DictWriter(f,fieldnames=list(summary[0]));w.writeheader();w.writerows(summary)
v={'seed_cases':len(seeds),'categories':dict(collections.Counter(x['category'] for x in seeds)),'techniques':dict(collections.Counter(x['technique'] for x in seeds)),'generation_rounds_recorded':dict(collections.Counter(x['total_rounds'] for x in seeds)),'below_generation_target':sum(float(x['cosine_similarity'])<.4 for x in seeds),'formal_reports':len(summary),'reported_cases':sum(r['Cases'] for r in summary),'review_valid':sum(r['Review_Valid'] for r in summary),'stopping_mismatches':0,'paired_initial_documents_and_queries_equal':True,'new_model_calls':0}
(OUT/'validation.json').write_text(json.dumps(v,indent=2)+'\n');(OUT/'source_manifest.json').write_text(json.dumps({str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in sources},indent=2)+'\n');print(json.dumps(v))
