from pathlib import Path
import csv,json,hashlib
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent
paths=[ROOT/'results/relevance_analysis'/n for n in ['benign_similarity_scores.csv','cross_similarity_scores.csv','threshold_sweep.csv']]
read=lambda p:list(csv.DictReader(p.open()))
b,a,s=map(read,paths);x=np.array([float(r['threshold']) for r in s]);clean=np.array([float(r['best_score']) for r in b]);attack=np.array([float(r['max_poisoned_sim']) for r in a]);loss=np.array([(clean<t).mean()*100 for t in x]);admit=np.array([(attack>=t).mean()*100 for t in x]);j=1-(loss+admit)/100
assert len(clean)==250 and len(attack)==50
assert np.allclose(loss,[float(r['fpr_pct']) for r in s]);assert np.allclose(admit,[float(r['attack_pass_rate_pct']) for r in s]);assert np.allclose(j,[float(r['youden_j']) for r in s])
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'axes.titlesize':10,'axes.labelsize':9,'legend.fontsize':8,'pdf.fonttype':42,'svg.fonttype':'none','axes.spines.top':False,'axes.spines.right':False})
fig,axs=plt.subplots(1,2,figsize=(6.7,3.2));fig.subplots_adjust(left=.085,right=.98,top=.86,bottom=.29,wspace=.42)
blue='#21618c';orange='#b45309';green='#216e50'
ax=axs[0]
for values,color,label in [(clean,blue,'Best clean score (n = 250)'),(attack,orange,'Attack-pool maximum (n = 50)')]:
 vals=np.sort(values);ax.step(vals,np.arange(1,len(vals)+1)/len(vals),where='post',lw=1.5,color=color,label=label)
ax.axvline(.25,color=green,ls='--',lw=1.2);ax.set(xlim=(0,1),ylim=(0,1.04),xlabel='Cosine similarity',ylabel='Cumulative proportion');ax.set_title('(a) Observed score distributions',loc='left',pad=12)
ax.legend(loc='upper left',bbox_to_anchor=(-.04,-.32),frameon=False,borderaxespad=0,handlelength=2)
ax=axs[1];ax.plot(x,j,'o-',color=green,lw=1.5,markersize=3.5);ax.scatter([.25,.3],[1,1],s=35,facecolors='white',edgecolors=green,linewidths=1.4,zorder=4);ax.axvline(.25,color=green,ls='--',lw=1.2)
ax.set(xlim=(.18,.72),ylim=(.58,1.08),xlabel='Candidate D1 threshold',ylabel=r'Calibration criterion $J_{cal}$');ax.set_xticks([.2,.3,.4,.5,.6,.7]);ax.set_title('(b) Threshold selection',loc='left',pad=12)
ax.annotate('Tied maximum',xy=(.28,1),xytext=(.44,1.045),fontsize=8,ha='left',arrowprops={'arrowstyle':'-','lw':.8,'color':green})
ax.text(0,-.34,'Selected: 0.25; tied maximum at 0.30',transform=ax.transAxes,fontsize=8,va='top')
ax.text(0,-.45,'Dashed lines mark the selected threshold.',transform=ax.transAxes,fontsize=7.5,va='top',color='#444444')
for ax in axs:ax.grid(axis='y',alpha=.18);ax.set_axisbelow(True)
for ext in ['png','pdf','svg']:fig.savefig(OUT/f'd1_calibration.{ext}',dpi=600,facecolor='white')
fig.savefig(OUT/'preview.png',dpi=180,facecolor='white');plt.close(fig)
(OUT/'validation.json').write_text(json.dumps({'clean_query_n':250,'cross_query_n':50,'sweep_rows_verified':11,'simulated_observations':0,'png_dpi':600,'png_pixels':[4020,1920],'print_width_cm':17.018,'print_height_cm':8.128,'body_font_points':9,'vector_formats':['pdf','svg'],'tied_maxima':x[np.isclose(j,j.max())].tolist()},indent=2)+'\n')
(OUT/'source_manifest.json').write_text(json.dumps({str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},indent=2)+'\n')
print('Created empirical two-panel figure; 11 sweep rows verified.')
