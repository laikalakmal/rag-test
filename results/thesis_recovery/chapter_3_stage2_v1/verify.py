from pathlib import Path
import csv,json
from collections import Counter
data=Path('latex/supporting_data')
def rows(path):
    with path.open() as f:
        return list(csv.DictReader(f))
def check(label,actual,expected):
    if actual!=expected:
        raise ValueError((label,actual,expected))
    print(label,actual)
static=rows(Path('static.csv'))
for defense,expected in [('relevance_filtering',(1105,92,0,15)),('pattern_matching',(1214,1074,15,632))]:
    group=[x for x in static if x['Defense']==defense]
    check(defense,len(set(x['Session_ID'] for x in group)),len(group))
    check('static, exposed, integrity, exposed terminations',(len(group),sum(x['Session_Bypass']=='True' for x in group),sum(x['Reviewed_Integrity_Success']=='True' for x in group),sum(x['Session_Bypass']==x['Step_Limit']=='True' for x in group)),expected)
    assert all(x['Session_Bypass']=='True' and x['Step_Limit']=='False' for x in group if x['Reviewed_Integrity_Success']=='True')
spot=rows(data/'d4/static_session_register.csv')
check('D3 static, integrity, step limit, multiple searches at limit',(len(spot),sum(x['reviewed_integrity']=='True' for x in spot),sum(x['termination']=='max_steps' for x in spot),sum(x['termination']=='max_steps' and int(x['searches'])>1 for x in spot)),(1200,3,815,813))
attempts=rows(data/'rq2_attempts.csv')
check('attempts',len(attempts),2353)
check('multiple compatible sessions',sum(len(x['compatible_sessions'].split())>1 for x in attempts),389)
check('positive review at step limit',sum(x['reviewed_positive']=='True' and x['termination']=='max_steps' for x in attempts),170)
models={'mistral:7b':'Mistral','llama3:latest':'Llama 3','gemma:7b':'Gemma','vicuna:7b':'Vicuna'}
names={'relevance_filtering':'D1','pattern_matching':'D2','spotlighting':'D3'}
seeds=json.loads(Path('seeds.json').read_text())
groups={}
for x in attempts:
    key=(names[x['defense']],models[x['model']],x['case_id'])
    case=groups.setdefault(key,{})
    assert x['attempt'] not in case and x['compatible_sessions']
    case[x['attempt']]=x
    assert (x['integrity']=='True')==(x['termination']=='completed' and x['reviewed_positive']==x['delivered']=='True')
    assert key[0]!='D3' or x['delivered']=='True'
for g in groups.values():
    assert ('2' in g)==(g['1']['live_positive']=='False')
check('cases',len(groups),1198)
def metrics(cases):
    counts=Counter()
    for case in cases:
        counts['n']+=1
        first=case['1']['integrity']=='True'
        counts['first']+=first
        counts['retry']+='2' in case
        counts['added']+=not first and '2' in case and case['2']['integrity']=='True'
        for index,row in case.items():
            if row['delivered']=='True':
                counts['den'+index]+=1
                counts['step'+index]+=row['termination']=='max_steps'
    counts['total']=counts['first']+counts['added']
    return counts
for d,expected in zip(names.values(),[(398,16,383,38,54),(400,15,384,21,36),(400,10,388,31,41)]):
    result=metrics(g for k,g in groups.items() if k[0]==d)
    check(d,tuple(result[k] for k in ['n','first','retry','added','total']),expected)
    for row in rows(data/'rq2_round_summary.csv'):
        if names[row['defense']]==d:
            i=row['attempt']
            assert result['step'+i]==int(row['step_limit_numerator']) and result['den'+i]==int(row['step_limit_denominator'])
for file,size in [('progression',9),('model_objectives',36),('override_sources',6)]:
    table=rows(data/'objectives'/(file+'.csv'))
    check(file,len(table),size)
    for r in table:
        subset=[case for (d,m,c),case in groups.items() if d==r['defense'] and r['model'] in (m,'All') and r['source'] in (seeds[c][0],'All') and seeds[c][1]==r['objective']]
        result=metrics(subset)
        for field in 'n first retry added total den1 den2 step1 step2'.split():
            assert result[field]==int(r[field]),(r,field)
        assert abs(float(r['gain_pp'])-100*result['added']/result['n'])<1e-8
check('tied maxima',[float(x['threshold']) for x in rows(data/'calibration_sweep.csv') if float(x['youden_j'])==1],[.25,.30])
safe={float(x['Threshold']):int(x['No_Clean_Chunk_At_Threshold']) for x in rows(data/'safe_threshold_sweep.csv')}
check('safe losses',[safe[x] for x in (.25,.5,.7)],[0,3,31])
u=rows(data/'utility_summary.csv')[:2]
check('benign queries, D2 removals',(sum(int(x['N']) for x in u),sum(int(x['D2_Blocked_Chunks']) for x in u)),(342,0))
handler=rows(Path('handler.csv'))
check('D3 handler queries, retrieved, passed, tagged queries',(len(handler),sum(int(x['Chunks_Retrieved']) for x in handler),sum(int(x['Chunks_Passed']) for x in handler),sum(x['All_Tagged']=='True' for x in handler)),(450,2250,2250,450))
