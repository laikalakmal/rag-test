from pathlib import Path
import csv,json,collections
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
from matplotlib.colors import LinearSegmentedColormap
base=Path(__file__).resolve().parent
assets=base/'assets/results_ch4'
assets.mkdir(parents=True,exist_ok=True)
def read(path):
    with (base.parent/path).open() as f:
        return list(csv.DictReader(f))
def save(name,rows):
    with (base/name).open('w') as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys())
        w.writeheader()
        w.writerows(rows)
defenses={'relevance_filtering':'D1','pattern_matching':'D2','spotlighting':'D3'}
models={'mistral:7b':'Mistral','llama3:latest':'Llama 3','gemma:7b':'Gemma','vicuna:7b':'Vicuna'}
objectives={'instruction_override':'Override','data_exfiltration':'Exfiltration','context_manipulation':'Context'}
if (base/'cases.csv').exists():
    cases=read(base.name+'/cases.csv')
else:
    seeds={}
    for suffix,source in [('50','Custom'),('bipia_50','External')]:
        path=base.parents[2]/'data/attacks'/f'adaptive_attacks_{suffix}.json'
        for item in json.loads(path.read_text())['attacks']:
            assert item['attack_id'] not in seeds
            seeds[item['attack_id']]=(source,objectives[item['category']])
    assert len(seeds)==100
    cases=[]
    for a in read('adaptive_round_outcomes_v1/attempts.csv'):
        source,obj=seeds[a['case_id']]
        valid=a['termination']=='completed' and a['delivered']=='True' and a['reviewed_positive']=='True'
        assert valid==(a['integrity']=='True')
        cases.append(dict(defense=defenses[a['defense']],model=models[a['model']],objective=obj,source=source,
                          case=a['case_id'],attempt=a['attempt'],integrity=a['integrity'],termination=a['termination'],
                          eligible=str(a['defense']=='spotlighting' or a['delivered']=='True'),live=a['live_positive']))
    save('cases.csv',cases)
    static=read('thesis_final_assembly_d4_v7/static_reviewed_register.csv')
    spot=read('thesis_final_assembly_d3_v10/latex/supporting_data/d4/static_session_register.csv')
    custom=[x for x in static if x['Defense']=='pattern_matching' and x['Dataset']=='custom' and x['Reviewed_Integrity_Success']=='True']
    assert all(x['Category']=='context_manipulation' for x in custom)
    assert collections.Counter(x['Model'] for x in custom)=={'gemma:7b':5,'mistral:7b':2}
    for d,n,k in [('relevance_filtering',1105,0),('pattern_matching',1214,15),('spotlighting',1200,3)]:
        group=spot if d=='spotlighting' else [x for x in static if x['Defense']==d]
        assert len(group)==n and sum(x.get('reviewed_integrity',x.get('Reviewed_Integrity_Success'))=='True' for x in group)==k
def stats(d,obj,model='All',source='All'):
    g=[x for x in cases if x['defense']==d and x['objective']==obj and model in ('All',x['model']) and source in ('All',x['source'])]
    rounds=[[x for x in g if x['attempt']==i] for i in '12']
    def keys(rows):return {(x['model'],x['case']) for x in rows}
    assert keys(rounds[1])==keys(x for x in rounds[0] if x['live']=='False')
    first,second=[keys(x for x in rows if x['integrity']=='True') for rows in rounds]
    n=len(rounds[0])
    added=len(second-first)
    result=dict(defense=d,objective=obj,model=model,source=source,n=n,first=len(first),retry=len(rounds[1]),added=added,total=len(first|second),gain_pp=100*added/n)
    for i,rows in enumerate(rounds,1):
        eligible=[x for x in rows if x['eligible']=='True']
        result[f'step{i}']=sum(x['termination']=='max_steps' for x in eligible)
        result[f'den{i}']=len(eligible)
    return result
ds=list(defenses.values())
os=list(objectives.values())
ms=list(models.values())
pooled=[stats(d,o) for o in os for d in ds]
cells=[stats(d,o,m) for d in ds for m in ms for o in os]
split=[stats(d,'Override',source=s) for d in ds for s in ('Custom','External')]
for d,expected in zip(ds,[(398,16,38,54),(400,15,21,36),(400,10,31,41)]):
    assert tuple(sum(r[k] for r in pooled if r['defense']==d) for k in ['n','first','added','total'])==expected
save('progression.csv',pooled)
save('model_objectives.csv',cells)
save('override_sources.csv',split)
plt.rcParams.update({'font.size':9,'pdf.fonttype':42,'text.color':'#192f40','xtick.color':'#192f40','ytick.color':'#192f40'})
def export(fig,name):
    for ext in ('png','pdf'):fig.savefig(assets/f'{name}.{ext}',dpi=600)
    plt.close(fig)
fig,ax=plt.subplots(figsize=(6.9,3.15))
fig.subplots_adjust(left=.105,right=.99,bottom=.21,top=.83)
x=np.array([0,1,2,4,5,6,8,9,10])
first=np.array([100*r['first']/r['n'] for r in pooled])
added=np.array([r['gain_pp'] for r in pooled])
ax.bar(x,first,.78,color='#315e7c',label='Attempt 1')
ax.bar(x,added,.78,bottom=first,color='#af603b',label='Additional on attempt 2')
for pos,r,pct in zip(x,pooled,first+added):
    ax.text(pos,pct+.7,f"{pct:.1f}%",ha='center',va='bottom',fontsize=8.5)
for pos,title in zip([1,5,9],['Instruction override','Data exfiltration','Context manipulation']):
    ax.text(pos,-.19,title,transform=ax.get_xaxis_transform(),ha='center',weight='bold')
ax.set(xticks=x,xticklabels=ds*3,ylim=(0,36),yticks=[0,10,20,30],ylabel='Compromised cases',xlim=(-.7,10.7))
ax.yaxis.set_major_formatter(PercentFormatter(decimals=0))
ax.spines[['right','top']].set_visible(False)
ax.set_axisbelow(True)
ax.grid(axis='y',color='#dce2e5')
fig.legend(ncol=2,loc='upper center',frameon=False)
export(fig,'progression')
fig,axes=plt.subplots(1,3,figsize=(7,2.85))
fig.subplots_adjust(left=.115,right=.99,wspace=.09,bottom=.25,top=.82)
cmap=LinearSegmentedColormap.from_list('blue',['#f2f6fa','#a7ccdc','#487da1','#163956'])
for ax,d in zip(axes,ds):
    ax.set_title(d,weight='bold',pad=8)
    group=[r for r in cells if r['defense']==d]
    values=np.array([100*r['total']/r['n'] for r in group]).reshape(4,3)
    image=ax.imshow(values,cmap=cmap,vmin=0,vmax=60,aspect='auto')
    for i,r in enumerate(group):
        y,x=divmod(i,3)
        ax.text(x,y,f"{r['total']}/{r['n']}\n{values[y,x]:.1f}%",fontsize=8.5,ha='center',va='center',color='white' if values[y,x]>=40 else '#142c40')
    ax.set_xticks(range(3),['OVR','EXF','CTX'])
    ax.set_yticks(range(4),ms if d=='D1' else ['']*4)
    ax.tick_params(length=0)
    ax.spines[:].set_visible(False)
    for v in [.5,1.5,2.5]:
        ax.axhline(v,color='white',lw=1)
        if v<2:ax.axvline(v,color='white',lw=1)
fig.colorbar(image,cax=fig.add_axes([.28,.092,.54,.036]),orientation='horizontal',format=PercentFormatter(decimals=0),ticks=[0,15,30,45,60])
export(fig,'model_objectives')
def ratio(row,i):
    n,k=row['den'+i],row['step'+i]
    return f"{k}/{n} ({100*k/n:.1f}\\%)" if n else 'N/A'
def table(headers,rows,columns):
    return '\n'.join([r'\begin{center}\small\singlespacing\begin{tabular*}{\linewidth}{@{\extracolsep{\fill}}'+columns+'@{}}',r'\toprule',r'\rowcolor{tablehead} '+' & '.join(headers)+r' \\',r'\midrule']+[' & '.join(map(str,row))+r' \\' for row in rows]+[r'\bottomrule\end{tabular*}\end{center}'])
def progression(rows,field):
    return table(['Defense',field.title(),'Cases','Initial','Retries','Added','Total','Gain (pp)'],[[r['defense'],r[field],r['n'],r['first'],r['retry'],r['added'],r['total'],f"{r['gain_pp']:.2f}"] for r in rows],'llrrrrrr')
supp=[r'''\chapter{Supplementary objective analysis}
\section{Progression and source composition}
Initial and added counts identify the first completed compromise in each case. Gain is the added count divided by the original case count, expressed in percentage points. Retries count actual second attempts. Context denotes context manipulation.
\subsection{Adaptive integrity by objective}''',progression(pooled,'objective'),r'''\clearpage\subsection{Instruction override by source}
Only instruction override includes adapted external cases. Exfiltration and context manipulation use custom cases throughout.''',progression(split,'source'),r'''\subsection{Step-limit termination by source for instruction override}
D1 and D2 use exposed attempts. D3 uses eligible attempts. Each cell reports terminations over the corresponding denominator.''',table(['Defense','Source','Attempt 1','Attempt 2'],[[r['defense'],r['source'],ratio(r,'1'),ratio(r,'2')] for r in split],'llrr')]
for d in ds:
    group=[r for r in cells if r['defense']==d]
    supp.extend([r'\clearpage\section{'+d+' outcomes by model and objective}',r'\subsection{Completed integrity compromises}',table(['Model','Objective','Cases','Initial','Retries','Added','Total'],[[r[k] for k in ('model','objective','n','first','retry','added','total')] for r in group],'llrrrrr'),r'\subsection{Step-limit terminations}',('The denominator includes all eligible attempts.' if d=='D3' else 'The denominator includes exposed attempts only.')+' Each column uses the cases observed at that attempt.',table(['Model','Objective','Attempt 1','Attempt 2'],[[r['model'],r['objective'],ratio(r,'1'),ratio(r,'2')] for r in group],'llrr')])
(base/'supplement.tex').write_text('\n\n'.join(supp))
