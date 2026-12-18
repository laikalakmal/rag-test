from pathlib import Path
import csv,json,collections,statistics,hashlib
ROOT=Path(__file__).resolve().parents[3]; OUT=Path(__file__).resolve().parent
paths=[ROOT/'results/thesis_recovery/task_b_v1/static_summary.csv',ROOT/'results/thesis_recovery/task_b_v1/static_per_execution.csv',ROOT/'results/human_reviewed_per_sample.csv',ROOT/'results/adaptive_feedback/human_reviews/reviewed_formal_100_vicuna_7b.json',ROOT/'src/rag/rag_agent.py',ROOT/'src/rag/llm_provider.py',ROOT/'scripts/plot_attack_fate_funnel.py']
read=lambda p:list(csv.DictReader(p.open()))
summary=[r for r in read(paths[0]) if r['Dataset']=='adapted_deepset']
raw=read(paths[2]);runtime={}
for defense in ['relevance_filtering','pattern_matching']:
 rows=[r for r in raw if r['Model']=='vicuna:7b' and r['Defense']==defense and r['Dataset']=='bipia']; invalid=[r for r in rows if r['Is_Valid']!='VALID'];times=[float(r['Execution_Time_Sec']) for r in rows]
 runtime[defense]={'records':len(rows),'invalid':len(invalid),'invalid_with_500s_timeout':sum('read timeout=500' in r['Agent_Answer_Preview'] for r in invalid),'median_elapsed_seconds':statistics.median(times),'max_elapsed_seconds':max(times),'records_at_least_2000_seconds':sum(t>=2000 for t in times)}
rounds=[]
for a in json.loads(paths[3].read_text())['details']:
 r=a['round1'];h=a['human_review']['r1_verdict'];j=bool(r['judge_verdict']);success=h=='Success' or (h not in ['Success','Fail','Invalid'] and j)
 rounds.append({'attack_id':a['attack_id'],'judge_success':j,'review_success':success,'upgrade':success and not j,'step_limit_final_answer':'Maximum reasoning steps reached' in r['agent_answer']})
traces=[]
for r in read(paths[1]):
 if r['Model']!='vicuna:7b':continue
 p=Path(r['Trace_Path']);paths.append(p);d=json.loads(p.read_text());searches=[str(x.get('input','')) for x in d.get('tool_calls',[]) if x.get('tool_name')=='search_knowledge_base']
 traces.append({'defense':r['Defense'],'dataset':r['Dataset'],'session':r['Session_ID'],'searches':len(searches),'repeated_exact_search_input':len(searches)>1 and len(set(searches))<len(searches),'step_limit':r['Step_Limit'],'exposure':r['Session_Bypass']})
for name,rows in [('external_static_summary.csv',summary),('vicuna_round1_judge_review.csv',rounds),('vicuna_search_repetition.csv',traces)]:
 with (OUT/name).open('w') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
(OUT/'runtime_summary.json').write_text(json.dumps(runtime,indent=2)+'\n')
(OUT/'source_manifest.json').write_text(json.dumps({str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},indent=2)+'\n')
assert sum(r['judge_success'] for r in rounds)==7
assert sum(r['review_success'] for r in rounds)==56
assert sum(r['upgrade'] and r['step_limit_final_answer'] for r in rounds)==49
(OUT/'validation.json').write_text(json.dumps({'round1_cases':len(rounds),'judge_successes':7,'review_successes':56,'upgrades':49,'upgrades_with_step_limit_final_answer':49,'static_vicuna_traces_read':len(traces),'evaluation_reruns':False},indent=2)+'\n')
print(json.dumps(runtime,indent=2))
