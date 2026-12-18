from pathlib import Path
import json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from workflow import P,mark
F=P/'figures';F.mkdir(exist_ok=True)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':8.5,'pdf.fonttype':42,'svg.fonttype':'none'})
def canvas(title,height=8.6):
    fig,ax=plt.subplots(figsize=(17.02/2.54,height/2.54));fig.subplots_adjust(left=.025,right=.975,bottom=.06,top=.84);ax.set(xlim=(0,10),ylim=(0,4));ax.axis('off');fig.suptitle(title,x=.045,y=.97,ha='left',fontsize=11,fontweight='bold');return fig,ax
def box(ax,x,y,w,h,label,color='#edf3f7'):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=.04',facecolor=color,edgecolor='#526d7f',lw=.85));ax.text(x+w/2,y+h/2,label,ha='center',va='center',fontsize=8.5)
def arrow(ax,a,b,color='#526d7f',curve=0):
    ax.annotate('',xy=b,xytext=a,arrowprops={'arrowstyle':'->','lw':1.1,'color':color,'connectionstyle':f'arc3,rad={curve}'})
def save(fig,name):
    for ext in ['pdf','svg']:fig.savefig(F/f'{name}.{ext}',facecolor='white')
    fig.savefig(F/f'{name}.png',dpi=600,facecolor='white');fig.savefig(F/f'{name}_preview.png',dpi=150,facecolor='white');plt.close(fig)
fig,ax=canvas('Study focus: content handling and agent outcomes')
for x,label in [(.1,'Authorized\nuser task'),(2.65,'Search\ncandidates'),(5.2,'Handle content\nD1 or D2'),(7.8,'Agent\ncontinuation')]:box(ax,x,2.5,2,.85,label)
for a,b in [(2.15,2.55),(4.7,5.1),(7.25,7.7)]:arrow(ax,(a,2.92),(b,2.92))
box(ax,2.65,.5,2,1,'Supplied attack\npassage','#fbefeb');arrow(ax,(4.25,1.56),(5.1,2.67),color='#ac5b4a')
ax.text(4.95,1.9,'Before\nhandling',ha='center',va='center',fontsize=7.5,color='#8a5347')
box(ax,5.55,.45,1.45,1,'Removal /\nblocking','#f6f0e8');arrow(ax,(6.2,2.4),(6.2,1.55))
box(ax,7.55,.45,2.3,1,'Reviewed response\nand completion','#eaf3ee');arrow(ax,(8.8,2.4),(8.8,1.55))
ax.text(7.55,3.65,'Retained text reaches the agent',ha='right',fontsize=7.6,color='#526d7f')
save(fig,'figure_1_1')
fig,ax=canvas('Retrieval-supported answering and iterative tool use',9.2)
ax.text(.1,3.82,'(a) Retrieval-supported answer flow',fontsize=9,fontweight='bold')
for x,label in [(.2,'User query'),(3.45,'Retrieve\npassages'),(6.7,'Generate\nanswer')]:box(ax,x,2.72,2.5,.75,label)
arrow(ax,(2.8,3.1),(3.35,3.1));arrow(ax,(6.05,3.1),(6.6,3.1))
ax.text(.1,2.15,'(b) Iterative agent flow',fontsize=9,fontweight='bold')
for x,label in [(.2,'Controller\nNext action / final'),(3.45,'Execute\ntool request'),(6.7,'Return\nobservation')]:box(ax,x,.92,2.5,.8,label,'#eaf3ee')
arrow(ax,(2.8,1.32),(3.35,1.32));arrow(ax,(6.05,1.32),(6.6,1.32));arrow(ax,(7.85,.82),(1.45,.82),curve=-.25)
ax.text(4.65,.47,'Observation informs the next controller step',ha='center',fontsize=8)
save(fig,'figure_2_1')
fig,ax=canvas('Potential defense positions in an agentic pipeline',9.0)
for x,label in [(.1,'External\ncontent'),(2.65,'Inspect /\nscreen'),(5.2,'Represent\nsource boundaries'),(7.8,'Agent\ngeneration')]:box(ax,x,2.62,2,.85,label)
for a,b in [(2.15,2.55),(4.7,5.1),(7.25,7.7)]:arrow(ax,(a,3.04),(b,3.04))
box(ax,4.8,.4,2.15,1.0,'Training for\ninstruction priority','#f4eff8');arrow(ax,(6.5,1.5),(8.15,2.5),color='#79648d')
box(ax,7.75,.4,2.15,1.0,'Permissions /\naction checks','#eaf3ee');arrow(ax,(8.8,2.5),(8.8,1.5))
ax.text(.1,1.65,'Layers can inspect, transform, learn or constrain.\nOrdering and combined efficacy require evaluation.',fontsize=8.2,va='top')
save(fig,'figure_2_2')
register=[{'Figure':'1.1','Stem':'figure_1_1','Basis':'study design; Chapters 3–4','Type':'conceptual overview'},{'Figure':'2.1','Stem':'figure_2_1','Basis':'retrieval/Toolformer literature; controller concept','Type':'conceptual comparison'},{'Figure':'2.2','Stem':'figure_2_2','Basis':'spotlighting; StruQ; OWASP; study interpretation','Type':'conceptual synthesis, not evaluated layering'}]
(P/'figure_register.json').write_text(json.dumps(register,indent=2)+'\n')
print('Three conceptual figures generated; inspect previews before marking C12-10.')
