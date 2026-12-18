import csv,json
from pathlib import Path
from collections import defaultdict
def read(p):return list(csv.DictReader(open(p)))
S=read('static_by_objective.csv'); A=read('adaptive_by_objective.csv')
ds=['relevance_filtering','pattern_matching','spotlighting']
def metric(rows,title,num,den,hi):
    sets=[]
    for d in ds:
        group=[r for r in rows if r['defense']==d]
        sets.append([[num(r),int(r[den])] for r in group if num(r)!=None])
    return dict(title=title,series=sets,max=hi)
def n(k):return lambda r:int(r[k]) if r[k] else None
D={}
D['4A_static_objectives']=dict(metrics=[metric(S,'(a) Admission',n('exposure'),'eligible',100),metric(S,'(b) Compromise',n('integrity'),'eligible',8),metric(S,'(c) Step limit',n('step_limit'),'step_denominator',100)])
D['4G_adaptive_objectives']=dict(metrics=[metric(A,'(a) Cumulative\ncompromise',lambda r:int(r['integrity1'])+int(r['integrity2']),'n1',40),metric(A,'(b) Step limit\nat attempt 1',n('step1'),'den1',80),metric(A,'(c) Step limit\nat attempt 2',n('step2'),'den2',80)])
def grouped(key,labels,ylabel,series):D[key]=dict(labels=labels,ylabel=ylabel,series=series)
R=read('../adaptive_round_outcomes_v1/attempts.csv')
lookup={(r['defense'],r['model'],r['case_id'],r['attempt']):r for r in R}
def calc(g,k,v):return [sum(r[k]==v for r in g),len(g)]
paired={}
for a in ['1','2']:
    paired['Attempt '+a]=[calc([lookup[d,r['model'],r['case_id'],a] for r in R if r['defense']==d and r['attempt']=='2'],'delivered','True') for d in ds[:2]]
grouped('4B_paired_admission',['D1 Relevance filtering','D2 Pattern matching'],'Payload admission',paired)
static=read('../thesis_final_assembly_d4_v7/static_reviewed_register.csv')
spot=read('../thesis_final_assembly_d3_v10/latex/supporting_data/d4/static_session_register.csv')
adaptive_integrity = {r['defense']: r for r in read('../adaptive_round_outcomes_v1/cumulative_integrity.csv')}
D['4C_integrity'] = {
    'static': [calc([r for r in static if r['Defense'] == d], 'Reviewed_Integrity_Success', 'True')
               for d in ds[:2]] + [calc(spot, 'reviewed_integrity', 'True')],
    'adaptive': [[int(adaptive_integrity[d][key]) for key in ('first', 'additional', 'cases')] for d in ds],
}
for key,ids,labels in [('4D_filter_limits',ds[:2],['D1 Relevance filtering','D2 Pattern matching']),('4E_spotlighting_limits',ds[2:],['D3 Spotlighting'])]:
    series={'Static':[calc([r for r in static if r['Defense']==d and r['Session_Bypass']=='True'],'Step_Limit','True') if d!=ds[2] else calc(spot,'termination','max_steps') for d in ids]}
    for a in ['1','2']:series['Attempt '+a]=[calc([r for r in R if r['defense']==d and r['attempt']==a and (d==ds[2] or r['delivered']=='True')],'termination','max_steps') for d in ids]
    grouped(key,labels,'Step-limit termination',series)
grouped('4F_model_limits',['Mistral','Llama 3','Gemma','Vicuna'],'Step-limit termination',{'Attempt '+a:[calc([r for r in R if r['defense']==ds[2] and r['model']==m and r['attempt']==a],'termination','max_steps') for m in ['mistral:7b','llama3:latest','gemma:7b','vicuna:7b']] for a in ['1','2']})
D['4H_threshold']=[[float(r['Threshold']),int(r['No_Clean_Chunk_At_Threshold']),int(r['Safe_Type_Query_N'])] for r in read('../thesis_final_assembly_d3_v10/latex/supporting_data/safe_threshold_sweep.csv')]
Path('thesis_figures/data.json').write_text(json.dumps(D,indent=2))
