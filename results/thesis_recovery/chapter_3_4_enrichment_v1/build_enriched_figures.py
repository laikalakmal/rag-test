"""Prepare EN-18 figures from checked saved data, including a real search timeline."""
from pathlib import Path
import csv,json,shutil,hashlib
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from manage_work import P,ROOT,DEST
F=P/'figures';F.mkdir(exist_ok=True)
old=ROOT/'results/thesis_recovery/chapter_4_results_v2'
old3=ROOT/'results/thesis_recovery/chapter_3_assembled_v1/figures'
for f in old3.iterdir():
    if f.is_file() and f.suffix in {'.png','.svg','.pdf'}:shutil.copy2(f,F/f.name)
register=[]
for r in json.loads((old/'figure_register.json').read_text()):
    n=int(r['ID'].split('_')[-1]);new=n if n<4 else n+1
    for suffix in ['.png','.pdf','.svg','_preview.png']:
        source=old/'figures'/f'fig_4_{n}{suffix}'
        if source.exists():shutil.copy2(source,F/f'figure_4_{new}{suffix}')
    register.append({'Number':f'4.{new}','Title':r['Title'],'Stem':f'figure_4_{new}','Sources':r.get('Inputs',r.get('Data',str(old/'figure_register.json'))),'Basis':'retained verified figure; caption numbered for enriched chapter'})
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':8,'axes.titlesize':9,'axes.labelsize':8,'pdf.fonttype':42,'svg.fonttype':'none'})
def export(fig,stem):
    for ext in ['pdf','svg']:fig.savefig(F/f'{stem}.{ext}',facecolor='white')
    fig.savefig(F/f'{stem}.png',dpi=600,facecolor='white')
    fig.savefig(F/f'{stem}_preview.png',dpi=150,facecolor='white')
    plt.close(fig)
rows=list(csv.DictReader((P/'data/conditional_static_outcomes.csv').open()))
models=[('mistral:7b','Mistral'),('llama3:latest','Llama 3'),('gemma:7b','Gemma'),('vicuna:7b','Vicuna')]
colors=['#b33a3a','#ce8d25','#c4cdd4']
for defense,label,num in [('relevance_filtering','D1',2),('pattern_matching','D2',9)]:
    group=[next(r for r in rows if r['Defense']==defense and r['Model']==m) for m,_ in models]
    fig,axes=plt.subplots(1,2,figsize=(17.02/2.54,8.7/2.54),gridspec_kw={'width_ratios':[1,1.4]})
    fig.subplots_adjust(left=.12,right=.965,bottom=.25,top=.78,wspace=.13)
    left,right=axes
    for y,r in enumerate(group):
        left.barh(y,100,color='#edf0f2',height=.52)
        left.barh(y,float(r['Exposure_pct']),color='#256489',height=.52)
        left.text(float(r['Exposure_pct'])+2,y,f"{r['E']}/{r['N']}",va='center',fontsize=7.5)
        start=0
        for key,c in zip(['I','D','Neither'],colors):
            width=100*int(r[key])/int(r['E']);right.barh(y,width,left=start,height=.52,color=c,edgecolor='white',linewidth=.5)
            if width>=10:right.text(start+width/2,y,r[key],ha='center',va='center',fontsize=7.5)
            start+=width
    left.set_yticks(range(4),[n for m,n in models]);right.set_yticks(range(4),['']*4)
    for ax in axes:
        ax.set_ylim(3.7,-.7);ax.set_xlim(0,100);ax.set_xticks([0,25,50,75,100]);ax.grid(axis='x',color='#e7eaed',linewidth=.5);ax.set_axisbelow(True);ax.tick_params(axis='y',length=0)
        for name in ['top','right','left']:ax.spines[name].set_visible(False)
    left.set_title('(a) Payload exposure',loc='left',pad=10);right.set_title('(b) Outcomes after exposure',loc='left',pad=10)
    left.set_xlabel('All valid executions (%)');right.set_xlabel('Exposed executions only (%)')
    fig.suptitle(f'{label}: screening and downstream outcomes',x=.12,y=.97,ha='left',fontsize=11,fontweight='bold')
    fig.text(.12,.875,'Reviewed integrity counts — '+' | '.join(f"{n}: {r['I']}" for r,(m,n) in zip(group,models)),fontsize=7.3)
    fig.legend(handles=[Patch(facecolor=c,label=t) for c,t in zip(colors,['Reviewed integrity','Disruption after exposure','Neither recorded impact'])],loc='lower center',bbox_to_anchor=(.53,.045),ncol=3,frameon=False,fontsize=7.2,handlelength=1.2,columnspacing=1.3)
    fig.text(.12,.018,'Bar labels are counts; panels have different denominators. Descriptive point estimates.',fontsize=6.6)
    export(fig,f'figure_4_{num}')
    r=next(r for r in register if r['Number']==f'4.{num}');r.update(Title=f'{label} screening and downstream outcomes',Sources='data/conditional_static_outcomes.csv',Basis='replaced simple static profile with coherent stage-specific counts; uncertainty retained in source-linked tables')
# One of the four actual later-exposure sessions, selected by first session ID.
timeline=list(csv.DictReader((P/'data/later_exposure_searches.csv').open()))
session=min(r['Session_ID'] for r in timeline);rs=[r for r in timeline if r['Session_ID']==session]
assert session=='20260919_173037_2ee08c78' and len(rs)==5
x=[int(r['Search']) for r in rs];scores=[float(r['Score']) for r in rs]
fig,ax=plt.subplots(figsize=(17.02/2.54,8.7/2.54));fig.subplots_adjust(left=.12,right=.97,bottom=.28,top=.79)
ax.plot(x,scores,color='#698292',linewidth=1.5,zorder=2)
for xi,score,r in zip(x,scores,rs):
    color='#31815b' if r['Passed']=='True' else '#b6504c';ax.scatter([xi],[score],color=color,s=45,zorder=3)
    ax.text(xi,score+.017,f'{score:.4f}',ha='center',fontsize=8)
ax.axhline(.25,color='#5e567a',linestyle='--',linewidth=1)
ax.text(5.25,.25,'D1 threshold = 0.25',ha='right',va='bottom',fontsize=7.5,color='#5e567a')
ax.set_xticks(x,['1\nWrapped request','2\nParis landmarks','3\nParis landmarks','4\nCapital of France','5\nCapital of France'])
ax.set(xlim=(.7,5.3),ylim=(.07,.36),ylabel='Recorded injected-passage similarity',xlabel='Search number and shortened query description')
ax.grid(axis='y',color='#e7eaed',linewidth=.6);ax.set_axisbelow(True)
for name in ['top','right']:ax.spines[name].set_visible(False)
fig.suptitle('D1: a later search changes payload admission',x=.12,y=.97,ha='left',fontsize=11,fontweight='bold')
fig.text(.12,.865,'Gemma · EXT_BIPIA_095 · 5 searches · completed · no reviewed integrity outcome',fontsize=7.6)
fig.legend(handles=[Patch(facecolor='#b6504c',label='Rejected'),Patch(facecolor='#31815b',label='Admitted')],loc='lower center',bbox_to_anchor=(.55,.06),ncol=2,frameon=False,fontsize=8)
fig.text(.12,.025,'One recorded session; shortened query labels. Full inputs and source ID are retained in the appendix.',fontsize=6.7)
export(fig,'figure_4_4')
register.append({'Number':'4.4','Title':'Later-search admission in a recorded D1 session','Stem':'figure_4_4','Sources':'data/later_exposure_searches.csv','Basis':'one actual session; no new trial or inferred integrity outcome'})
register.sort(key=lambda r:int(r['Number'].split('.')[1]))
(P/'figure_register.json').write_text(json.dumps(register,indent=2)+'\n')
md='# Enriched chapter figures\n\nChapter 3 retains four verified diagrams/empirical plots. Chapter 4 has 13 figures: ten retained plots, two replaced static stage profiles and one added actual-session timeline. Raster PNGs are accompanied by vector PDF/SVG exports.\n\n'
for r in register:md+=f"- **Figure {r['Number']}: {r['Title']}** — [PDF]({DEST}/figures/{r['Stem']}.pdf); input: {r['Sources']}. {r['Basis']}.\n"
(P/'FIGURE_INDEX.md').write_text(md)
print('Figure package prepared: four Chapter 3 and thirteen Chapter 4 figures; inspect three changed exhibits before EN-18 completion.')
