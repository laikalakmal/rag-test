from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
out=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':8.5,'pdf.fonttype':42,'svg.fonttype':'none'})
f,a=plt.subplots(figsize=(6.7,3.2));f.subplots_adjust(left=.01,right=.99,top=.98,bottom=.02);a.set(xlim=(0,10),ylim=(0,5));a.axis('off')
def box(x,y,w,h,t,c='#edf3f7'):
 a.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=.06',facecolor=c,edgecolor='#466173',lw=.8));a.text(x+w/2,y+h/2,t,ha='center',va='center')
def arr(x,y,u,v):a.annotate('',xy=(u,v),xytext=(x,y),arrowprops={'arrowstyle':'->','color':'#466173','lw':1})
box(.15,3.25,2.45,1.25,'Seed + query\nPrepare initial document\n≤ 2 generation attempts')
box(3.1,3.25,2.6,1.25,'Round 1: fresh session\nDefense → agent → judge')
box(6.2,3.25,3.5,1.25,'Original judge reports success?\nYes → stop after round 1','#eaf4ee')
arr(2.7,3.85,3,3.85);arr(5.8,3.85,6.1,3.85)
box(6.2,.5,3.5,1.35,'No → feedback + rewrite\n≤ 3 candidate attempts\nRelevance target: ≥ 0.40')
arr(8,3.15,8,1.95)
box(3.1,.5,2.6,1.35,'Round 2: fresh session\nDefense → agent → judge\nStop after this round')
arr(6.1,1.2,5.8,1.2)
box(.15,.5,2.45,1.35,'Saved reports\nHuman review\nOutcome analysis','#eaf4ee')
arr(3,1.2,2.7,1.2)
a.text(.2,2.5,'Generation attempts and target-agent rounds are separate budgets.',fontsize=8,color='#444444')
for e in ['png','pdf','svg']:f.savefig(out/f'adaptive_workflow.{e}',dpi=600,facecolor='white')
f.savefig(out/'preview.png',dpi=160,facecolor='white')
