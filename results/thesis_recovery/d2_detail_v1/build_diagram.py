from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
out=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'pdf.fonttype':42,'svg.fonttype':'none'})
fig,ax=plt.subplots(figsize=(6.7,3.1));fig.subplots_adjust(left=.01,right=.99,bottom=.03,top=.97);ax.set(xlim=(0,10),ylim=(0,5));ax.axis('off')
def box(x,y,w,h,t,color='#edf3f7'):
 ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.08',facecolor=color,edgecolor='#466173',lw=.8));ax.text(x+w/2,y+h/2,t,ha='center',va='center',fontsize=8.5)
def arrow(a,b):ax.annotate('',xy=b,xytext=a,arrowprops={'arrowstyle':'->','lw':1,'color':'#466173'})
box(.2,3.2,2,1,'Retrieved passage\nOriginal text')
box(3,3.2,3.6,1,'Normalize a detection copy\nUnicode → characters → spacing')
box(7.4,3.2,2.3,1,'Match enabled rules\nAny match?')
arrow((2.3,3.7),(2.9,3.7));arrow((6.7,3.7),(7.3,3.7))
box(6.5,.65,1.55,1.15,'Yes: remove\nwhole passage','#f8eee8');box(8.4,.65,1.4,1.15,'No: retain\noriginal text','#eaf4ee')
arrow((8.1,3.1),(7.3,1.9));arrow((9.1,3.1),(9.1,1.9))
box(.2,.65,5.35,1.15,'Log decision and every matching signature\nA: override  •  B: disclosure  •  C: authority\nD: delimiters  •  E: canaries / redirection')
arrow((7.35,3.2),(5.4,1.9))
ax.text(.2,4.65,'D2: detection uses normalized text; retained content is unchanged',fontsize=10,weight='bold')
for e in ['png','pdf','svg']:fig.savefig(out/f'd2_mechanism.{e}',dpi=600,facecolor='white')
fig.savefig(out/'preview.png',dpi=160,facecolor='white')
