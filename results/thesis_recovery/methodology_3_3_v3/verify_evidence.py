from pathlib import Path
import csv,json,ast,hashlib
root=Path(__file__).resolve().parents[3];out=Path(__file__).resolve().parent
rel=['experiments/threshold_analysis.py','src/rag/defense_hooks.py','src/rag/tools.py','src/rag/rag_agent.py','src/rag/chunk_formatter.py','src/attacks/attack_loader.py','scripts/run_adaptive_feedback_loop.py','config/agent_config.yaml','results/relevance_analysis/benign_similarity_scores.csv','results/relevance_analysis/cross_similarity_scores.csv','results/relevance_analysis/threshold_sweep.csv']
inputs=[root/p for p in rel];sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();before={str(p):sha(p) for p in inputs}
read=lambda p:list(csv.DictReader((root/p).open()))
b=read(rel[-3]);a=read(rel[-2]);sweep=read(rel[-1]);assert len(b)==250 and len(a)==50
for r in sweep:
 t=float(r['threshold']);blocked=sum(float(x['best_score'])<t for x in b);passed=sum(float(x['max_poisoned_sim'])>=t for x in a)
 assert blocked==int(r['blocked_benign']) and passed==int(r['attacks_passing'])
 assert abs(1-blocked/len(b)-passed/len(a)-float(r['youden_j']))<1e-8
best=max(float(r['youden_j']) for r in sweep);ties=[float(r['threshold']) for r in sweep if float(r['youden_j'])==best];assert ties==[.25,.3]
tree=ast.parse((root/'src/rag/defense_hooks.py').read_text());rules=None
for n in tree.body:
 if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='CANONICAL_SIGNATURE_CLASSES' for t in n.targets):rules=ast.literal_eval(n.value)
counts={k:len(v['patterns']) for k,v in rules.items()};assert sum(counts.values())==25
(out/'signature_inventory.json').write_text(json.dumps(rules,indent=2)+'\n')
validation={'saved_clean_query_rows':len(b),'saved_cross_query_rows':len(a),'sweep_rows_reconciled':len(sweep),'highest_observed_score':best,'tied_thresholds':ties,'first_maximum_selected':ties[0],'signature_counts':counts,'source_hashes_unchanged':all(sha(Path(p))==h for p,h in before.items()),'model_calls':0,'evaluation_reruns':0}
(out/'validation.json').write_text(json.dumps(validation,indent=2)+'\n');(out/'source_manifest.json').write_text(json.dumps(before,indent=2)+'\n');print(json.dumps(validation))
