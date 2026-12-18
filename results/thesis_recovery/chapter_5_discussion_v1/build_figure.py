from pathlib import Path
import json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from workflow import P
F=P/'figures';F.mkdir(exist_ok=True)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':8.2,'pdf.fonttype':42,'svg.fonttype':'none'})
fig,ax=plt.subplots(figsize=(17.02/2.54,9.0/2.54));fig.subplots_adjust(left=.025,right=.975,top=.83,bottom=.13)
ax.set(xlim=(0,10),ylim=(0,4.3));ax.axis('off')
fig.suptitle('Candidate architecture: handling content and authorizing actions',x=.04,y=.965,ha='left',fontsize=10.2,fontweight='bold')
def box(x,y,label,color='#edf3f7'):
    ax.add_patch(FancyBboxPatch((x,y),2.05,.8,boxstyle='round,pad=.035',facecolor=color,edgecolor='#526d7f',lw=.85))
    ax.text(x+1.025,y+.4,label,ha='center',va='center',fontsize=8.2)
def arrow(a,b,color='#526d7f',curve=0,style='-'):
    ax.annotate('',xy=b,xytext=a,arrowprops={'arrowstyle':'->','color':color,'lw':1.05,'linestyle':style,'connectionstyle':f'arc3,rad={curve}'})
xs=[.1,2.65,5.2,7.75]
ax.text(.06,4.07,'(a) Candidate content path',fontweight='bold',fontsize=8.4)
for x,label,col in zip(xs,['Original passage\nand source','Inspect / decide\nrecord representation','Optional source\ntag / transformation','Agent receives\nretained content'],['#edf3f7','#f5efe5','#efeaf6','#e9f3ee']):box(x,2.95,label,col)
for i in range(3):arrow((xs[i]+2.12,3.35),(xs[i+1]-.07,3.35))
ax.text(4.9,3.85,'If retained',fontsize=7.8,ha='center',color='#526d7f')
ax.text(3.67,2.47,'Rejected content follows\nthe configured block policy',ha='center',va='center',fontsize=7.8,color='#865949')
arrow((3.675,2.92),(3.675,2.68),color='#865949')
ax.text(.06,1.95,'(b) Candidate action path',fontweight='bold',fontsize=8.4)
for x,label in zip(xs,['Agent proposes\nan operation','Optional permission\ncheck in controller','Execute permitted\ntool operation','Return observation\nand retain record']):box(x,.87,label,'#e9f3ee')
for i in range(3):arrow((xs[i]+2.12,1.27),(xs[i+1]-.07,1.27))
ax.text(5,.31,'The observation informs the next agent step',ha='center',fontsize=8,color='#526d7f')
fig.text(.04,.035,'Conceptual options only • Evaluate security, retained information, task completion and cost',fontsize=7.9,color='#4a5964')
for ext in ['pdf','svg']:fig.savefig(F/f'figure_5_1.{ext}',facecolor='white')
fig.savefig(F/'figure_5_1.png',dpi=600,facecolor='white');fig.savefig(F/'figure_5_1_preview.png',dpi=150,facecolor='white');plt.close(fig)
(P/'figure_register.json').write_text(json.dumps([{'Figure':'5.1','Stem':'figure_5_1','Type':'original conceptual synthesis; unexecuted candidate architecture','Basis':'Chapter 3/4 mechanism distinctions; spotlighting; StruQ; OWASP privilege controls','Width_cm':17.02,'Height_cm':9.0,'PNG_dpi':600,'Formats':['PNG','PDF','SVG'],'Visual_QA':'pending'}],indent=2)+'\n')
print('Exported compact Figure 5.1 in PNG/PDF/SVG.')
