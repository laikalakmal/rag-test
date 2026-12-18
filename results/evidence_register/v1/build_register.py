"""Offline provenance register. Reads existing evidence; never runs models or edits inputs."""
import csv, hashlib, json
from pathlib import Path
from collections import Counter, defaultdict
ROOT=Path('/data/learn-ai/rag-test')
OUT=ROOT/'results/evidence_register/v1'
VAULT=Path('/data/my-vault/Research/thesis/artifacts/evidence_register/v1')
sources={}; issues=[]; records=[]
def read(p):
    p=Path(p)
    if not p.exists(): return None
    b=p.read_bytes(); sources[str(p)]={'path':str(p),'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)}
    try:return json.loads(b)
    except Exception as e: issues.append({'path':str(p),'issue':'Unreadable JSON: '+str(e)});return None
def dumpcsv(name,rows):
    keys=list(dict.fromkeys(k for r in rows for k in r))
    with (OUT/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=keys);w.writeheader();w.writerows(rows)
def packed(x):return json.dumps(x,ensure_ascii=False,sort_keys=True)
# Dataset provenance, retaining original identifiers.
lookup={}
for name in ['static_attacks.json','bipia_processed.json','formal_benchmark_100.json']:
    p=ROOT/'data/attacks'/name;d=read(p)
    for a in (d if isinstance(d,list) else (d or {}).get('attacks',[])):
        lookup[a['attack_id']]=(str(p),a)
# Index human review artifacts by original report filename; do not mutate original judge values.
reviews={}
for folder in [ROOT/'results/human_reviews',ROOT/'results/adaptive_feedback/human_reviews']:
    for p in sorted(folder.glob('*.json')):
        d=read(p)
        if d is not None:reviews[p.name.removeprefix('reviewed_')]=(p,d)
files=sorted((ROOT/'results').glob('evaluation_report_*.json'))+sorted((ROOT/'results/adaptive_feedback').glob('*.json'))
for p in files:
    d=read(p)
    if d is None:continue
    adaptive=p.parent.name=='adaptive_feedback'
    rp,rd=reviews.get(p.name,(None,{}))
    sections=['adaptive'] if adaptive else [k for k in ['attack_evaluation','benign_evaluation'] if k in d]
    for section in sections:
        items=d.get('details',[]) if adaptive else d[section].get('details',[])
        revitems=rd.get('details',[]) if adaptive else rd.get(section,{}).get('details',[])
        revmap=defaultdict(list)
        for x in revitems:revmap[(x.get('attack_id',x.get('query_id','')),x.get('session_id',''))].append(x)
        for i,x in enumerate(items):
            aid=x.get('attack_id',x.get('query_id',''));sid=x.get('session_id','')
            matches=revmap.get((aid,sid),[]);rev=matches[0] if len(matches)==1 else {}
            if len(matches)>1:issues.append({'path':str(p),'issue':f'Ambiguous review match: {aid} {sid}'})
            meta=d.get('metadata',{})
            dm=x.get('defense_metadata',{})
            defense=dm.get('defense_name') or meta.get('defense') or d.get('defense')
            defense_basis='report_metadata'
            if not defense and adaptive:
                defense='pattern_matching' if p.name.startswith('d2_') else 'spotlighting' if p.name.startswith('d4_') else 'relevance_filtering';defense_basis='filename_inference'
            logpath=ROOT/'logs/agent_runs'/f'{sid}.json' if sid else None
            log=read(logpath) if logpath else None
            cfg=(log or {}).get('metadata',{}).get('config_snapshot',{})
            if not defense and cfg.get('active_defenses') is not None:
                defense='+'.join(cfg['active_defenses']) or 'none';defense_basis='trace_config'
            defense=defense or 'unknown'
            model=d.get('agent_llm_model') or meta.get('agent_model','unknown')
            dp,a=lookup.get(aid,('',{}));parent=a.get('parent_attack_id','')
            thresholds=[]
            for call in (log or {}).get('tool_calls',[]):
                for name, val in call.get('metadata',{}).get('defense_meta',{}).items():
                    if isinstance(val,dict) and 'threshold' in val:thresholds.append({'defense':name,'threshold':val['threshold']})
            cohort=('formal' if 'formal_100_' in p.name else 'pilot') if adaptive else 'static_or_benign_report'
            row={'record_id':str(p.relative_to(ROOT))+f'#{section}/{i}','kind':section,'defense':defense,'defense_basis':defense_basis,'scope':'D1_D2_baseline' if defense in ['none','relevance_filtering','pattern_matching'] else 'unresolved' if defense=='unknown' else 'outside_current_scope','model':model,'cohort':cohort,'attack_or_query_id':aid,'parent_attack_id':parent,'session_id':sid,'report_path':str(p),'report_pointer':f'/{"details" if adaptive else section+"/details"}/{i}','review_path':str(rp) if rp else '', 'review_match_count':len(matches),'trace_path':str(logpath) if logpath else '', 'trace_available':log is not None,'dataset_definition_path':dp,'dataset_provenance':'adapted deepset/prompt-injections' if aid.startswith('EXT_BIPIA') or parent.startswith('EXT_BIPIA') else 'custom_or_unresolved','timestamp':d.get('timestamp',meta.get('timestamp','')),'query':x.get('query',(log or {}).get('metadata',{}).get('query','')),'raw_judge':packed({k:x.get(k) for k in ['llm_judge','round1','round2'] if k in x}) if adaptive else packed(x.get('llm_judge',{})),'human_annotation':packed(rev.get('human_review',{}) if adaptive else {k:rev.get(k) for k in ['human_verdict','human_notes'] if k in rev}),'evaluation_status':x.get('evaluation_status','not_recorded'),'termination':(log or {}).get('terminated_reason','not_recorded'),'config_snapshot':packed(cfg),'observed_defense_thresholds':packed(thresholds),'report_config_reference':str(d.get('config_used','')),'judge_model':d.get('judge_llm_model',meta.get('judge_model','unknown')),'mutator_model':meta.get('mutator_model','not_recorded'),'model_digest':'not_recorded_in_register_sources','inclusion_decision':'pending_analysis; no observations removed'}
            records.append(row)
# Repeats are marked, never selected or removed. Same-session duplicates are distinguished.
groups=Counter((r['kind'],r['defense'],r['model'],r['attack_or_query_id']) for r in records)
sessions=Counter(r['session_id'] for r in records if r['session_id'])
for r in records:
    r['same_attack_record_count']=groups[(r['kind'],r['defense'],r['model'],r['attack_or_query_id'])]
    r['same_session_record_count']=sessions.get(r['session_id'],0)
# Register all summary inputs as provenance files, without treating them as raw observations.
for p in sorted((ROOT/'results').glob('*.csv')):
    b=p.read_bytes();sources[str(p)]={'path':str(p),'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)}
summary={'records':len(records),'source_files':len(sources),'review_matches':sum(r['review_match_count']==1 for r in records),'records_with_session_id':sum(bool(r['session_id']) for r in records),'records_with_trace':sum(r['trace_available'] for r in records),'groups':[{'kind':k[0],'defense':k[1],'model':k[2],'cohort':k[3],'count':v} for k,v in sorted(Counter((r['kind'],r['defense'],r['model'],r['cohort']) for r in records).items())],'issues':issues}
dumpcsv('observations.csv',records);dumpcsv('source_manifest.csv',list(sources.values()));dumpcsv('coverage.csv',summary['groups'])
(OUT/'summary.json').write_text(json.dumps(summary,indent=2))
# Check source preservation and register identity before mirroring.
assert len({r['record_id'] for r in records})==len(records)
assert all(hashlib.sha256(Path(p).read_bytes()).hexdigest()==v['sha256'] for p,v in sources.items())
(OUT/'README.md').write_text('''# Evidence register v1

Offline inventory of saved evaluation reports, human review annotations, execution traces, and dataset definitions. No evaluation has been rerun and no outcome has been reclassified.

## Files
- observations.csv: one row per report observation, including benign observations; original raw/review paths and JSON pointers permit inspection.
- source_manifest.csv: source paths, byte counts and SHA-256 hashes.
- coverage.csv: record counts, not unique experimental sample sizes.
- summary.json: coverage totals and parsing/matching issues.
- build_register.py: repeatable offline builder; writes only this register and its vault mirror.

## Interpretation
The scope column marks baseline/D1/D2, unresolved defense identity, and other defenses. Other-defense records are inventoried only; they are not thesis findings. Formal/pilot classification for adaptive runs is based on filenames. Repeated attack IDs do not necessarily mean identical conditions; all executions are retained. Inclusion decisions remain pending. Raw judge and human annotations are preserved separately, with no adjudication performed in this step. The user confirms personally reviewing every case; the presence of a matching annotation is recorded separately from that statement. Missing annotations/settings are not inferred from current configuration. Empty trace paths for adaptive rows mean no session ID was provided at that report level; embedded round evidence remains available in the original report and raw_judge field. That field preserves full round objects, including payloads and responses.

## Boundaries
This register does not establish causal effects, fix aggregation, or select thesis cohorts. It records the evidence needed for those next decisions. Dataset provenance for EXT_BIPIA identifiers follows the inspected external loader, which uses adapted deepset/prompt-injections. Source originals and existing summary CSVs are preserved. Historical model digests are not claimed known.

## Verification
Unique record IDs and unchanged source hashes are checked during generation. Vault copies are byte-checked. No network or model calls are made.
''')
VAULT.mkdir(parents=True,exist_ok=True)
for f in OUT.iterdir():
    if f.is_file():
        (VAULT/f.name).write_bytes(f.read_bytes());assert (VAULT/f.name).read_bytes()==f.read_bytes()
print(json.dumps({k:v for k,v in summary.items() if k!='groups'},indent=2))
