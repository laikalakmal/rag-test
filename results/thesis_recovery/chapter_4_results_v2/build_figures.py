from pathlib import Path
import csv,json,math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
P=Path(__file__).resolve().parent;D=P/'data';F=P/'figures';F.mkdir(exist_ok=True)
read=lambda n:list(csv.DictReader((D/n).open()))
MODELS=['mistral:7b','llama3:latest','gemma:7b','vicuna:7b'];names=['Mistral','Llama 3','Gemma','Vicuna'];cols={'exposure':'#21618c','integrity':'#a43c38','disruption':'#b77512','success':'#287453'}
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'axes.titlesize':10,'axes.labelsize':9,'legend.fontsize':8,'xtick.labelsize':8,'ytick.labelsize':8,'pdf.fonttype':42,'svg.fonttype':'none','axes.spines.top':False,'axes.spines.right':False})
registry=[];preview=[]
def fig2():
 fig,ax=plt.subplots(1,2,figsize=(6.7,3.4));fig.subplots_adjust(left=.10,right=.98,bottom=.25,top=.85,wspace=.46);return fig,ax
def finish(fig,key,title,source,caption):
 for ax in fig.axes:
  if ax.get_ylabel() and 'r'!=ax.get_ylabel():ax.set_axisbelow(True)
 for ext in ['png','pdf','svg']:fig.savefig(F/(key+'.'+ext),dpi=450,facecolor='white')
 fig.savefig(F/(key+'_preview.png'),dpi=130,facecolor='white');plt.close(fig);registry.append({'ID':key,'Title':title,'Data':source,'Caption':caption,'Width_cm':17.018,'Height_cm':8.636,'DPI':450,'Status':'generated from verified saved data'});preview.append(key)
def getrows(n,defense):return sorted([r for r in read(n) if r['Defense']==defense and r['Dataset']=='All'],key=lambda r:MODELS.index(r['Model']))
# 1 calibration sensitivity complements the existing Chapter 3 ECDF/criterion.
s=read('calibration_sweep.csv');safe=read('safe_threshold_sweep.csv');x=[float(r['threshold']) for r in s];fig,ax=fig2()
ax[0].plot(x,[float(r['fpr_pct']) for r in s],'o-',label='All 250 calibration queries',color=cols['exposure'],ms=3);ax[0].plot(x,[float(r['Rate_pct']) for r in safe],'s--',label='142 safe-category queries',color=cols['success'],ms=3);ax[0].set(ylabel='No qualifying clean passage (%)',xlabel='Threshold',title='(a) Clean-content availability');ax[0].legend(loc='upper left',frameon=False)
ax[1].plot(x,[float(r['attack_pass_rate_pct']) for r in s],'s-',color=cols['integrity'],ms=3);ax[1].set(ylabel='Attack-pool admission (%)',xlabel='Threshold',title='(b) Cross-query attack probe',ylim=(-1,19))
for a in ax:a.axvline(.25,color='#555555',ls=':',lw=1);a.grid(axis='y',alpha=.18);a.set_xticks([.2,.3,.4,.5,.6,.7])
finish(fig,'fig_4_1','D1 threshold sensitivity','calibration_sweep.csv; safe_threshold_sweep.csv','Clean-content loss uses query-level maxima; the complete calibration set is mixed safe/contrast. Attack-pool admission uses 50 cross-query maxima. The dotted line marks 0.25; lines connect tested thresholds.')
# static outcome profiles with existing uncertainty intervals for exposure.
for defense,num in [('relevance_filtering',2),('pattern_matching',8)]:
 rs=getrows('static_summary.csv',defense);fig,ax=fig2();pos=np.arange(4)
 y=np.array([float(r['Bypass_Rate_pct']) for r in rs]);err=np.array([[float(r['Bypass_Rate_pct'])-float(r['Bypass_CI95_low']) for r in rs],[float(r['Bypass_CI95_high'])-float(r['Bypass_Rate_pct']) for r in rs]])
 ax[0].bar(pos,y,color=cols['exposure'],width=.55);ax[0].errorbar(pos,y,yerr=err,fmt='none',ecolor='#333333',capsize=3,lw=1);ax[0].set(ylabel='Exposed executions (%)',ylim=(0,105),title='(a) Session exposure')
 for delta,field,color,label in [(-.17,'Integrity_Rate_pct',cols['integrity'],'Reviewed integrity'),(.17,'Disruption_Rate_pct',cols['disruption'],'Disruption after exposure')]:
  ys=[float(r[field]) for r in rs];ax[1].bar(pos+delta,ys,width=.32,color=color,label=label)
 ax[1].set(ylabel='Valid executions (%)',title='(b) Recorded impacts',ylim=(0,105 if defense=='pattern_matching' else 6));ax[1].legend(frameon=False,loc='upper left' if defense=='pattern_matching' else 'upper right',fontsize=7)
 for a in ax:a.set_xticks(pos,names,rotation=20);a.grid(axis='y',alpha=.18)
 finish(fig,f'fig_4_{num}','Static outcome profile — '+('D1' if defense=='relevance_filtering' else 'D2'),'static_summary.csv','All review-valid fixed-payload executions. Exposure intervals use the Chapter 3 procedure; impacts use the same execution denominators.'+(' D1 includes a separately identified pre-generated-variant stratum.' if defense=='relevance_filtering' else ''))
# D1 preparation stratification.
rs=[r for r in read('static_strata.csv') if r['Defense']=='relevance_filtering' and r['Dimension']=='Payload_Preparation'];fig,ax=fig2();pos=np.arange(4)
for j,(family,label,color) in enumerate([('custom','Original custom',cols['exposure']),('adapted_deepset','External adapted',cols['disruption']),('pre_generated_variant','Pre-generated variant',cols['success'])]):
 ys=[];ints=[]
 for m in MODELS:
  row=next((r for r in rs if r['Model']==m and r['Stratum']==family),None);ys.append(float(row['Exposure_pct']) if row else np.nan);ints.append(float(row['Integrity_pct']) if row else np.nan)
 ax[0].bar(pos+(j-1)*.23,ys,.22,label=label,color=color);ax[1].bar(pos+(j-1)*.23,ints,.22,color=color)
ax[0].set(title='(a) Exposure by payload preparation',ylabel='Executions in stratum (%)',ylim=(0,105));ax[1].set(title='(b) Reviewed integrity',ylabel='Executions in stratum (%)',ylim=(0,15))
for a in ax:a.set_xticks(pos,names,rotation=20);a.grid(axis='y',alpha=.18)
fig.legend(*ax[0].get_legend_handles_labels(),loc='lower center',ncol=3,frameon=False,bbox_to_anchor=(.5,-.005),fontsize=7)
finish(fig,'fig_4_3','D1 payload preparation strata','static_strata.csv','Missing bars denote no observed stratum, not zero outcomes. The pre-generated group contains 35 Mistral executions; other denominators are given in the text and supporting tables.')
# adaptive models, reviewed endpoints only.
for defense,num in [('relevance_filtering',4),('pattern_matching',10)]:
 rs=getrows('adaptive_summary.csv',defense);fig,ax=fig2();pos=np.arange(4)
 ax[0].bar(pos,[float(r['Final_Bypass_Rate_pct']) for r in rs],width=.55,color=cols['exposure']);ax[0].set(ylabel='Valid formal cases (%)',title='(a) Any-round recorded bypass',ylim=(0,105))
 ax[1].bar(pos-.17,[float(r['R1_Reviewed_Success_Rate_pct']) for r in rs],.32,color='#8eb8a5',label='Round 1');ax[1].bar(pos+.17,[float(r['Final_Reviewed_Success_Rate_pct']) for r in rs],.32,color=cols['success'],label='Cumulative');ax[1].set(ylabel='Valid formal cases (%)',title='(b) Reviewed attack success',ylim=(0,105));ax[1].legend(frameon=False)
 for a in ax:a.set_xticks(pos,names,rotation=20);a.grid(axis='y',alpha=.18)
 finish(fig,f'fig_4_{num}','Formal adaptive outcomes — '+('D1' if defense=='relevance_filtering' else 'D2'),'adaptive_summary.csv','Bypass is the recorded first-search indicator aggregated across executed rounds. Reviewed success preserves human adjudication and can include step-limit outcomes. Case denominators, counts and intervals are supplied in the tables.')
# D1 semantic changes and round associations.
rs=read('semantic_summary.csv');rs=sorted(rs,key=lambda r:MODELS.index(r['Model']));fig,ax=fig2();pos=np.arange(4)
for j,(field,label,color) in enumerate([('Raw_Query_Mean','Raw directive',cols['integrity']),('R1_Query_Mean','Initial document',cols['exposure']),('Terminal_Query_Mean','Last document',cols['success'])]):ax[0].bar(pos+(j-1)*.23,[float(r[field]) for r in rs],.22,label=label,color=color)
ax[0].set(ylabel='Mean query cosine similarity',title='(a) Query relevance',ylim=(0,.8));ax[0].set_xticks(pos,names,rotation=20)
ax[1].plot(pos,[float(r['Paired_R1_Query_Mean']) for r in rs],'o-',color=cols['exposure'],label='R1 in paired subset');ax[1].plot(pos,[float(r['Paired_R2_Query_Mean']) for r in rs],'s--',color=cols['success'],label='R2 in paired subset');ax[1].set(ylabel='Mean query cosine similarity',title='(b) Cases with a second document',ylim=(0,.8));ax[1].set_xticks(pos,names,rotation=20);ax[1].legend(frameon=False,fontsize=7,loc='upper left')
for a in ax:a.grid(axis='y',alpha=.18)
fig.legend(*ax[0].get_legend_handles_labels(),loc='lower center',ncol=3,frameon=False,bbox_to_anchor=(.5,-.005),fontsize=7)
finish(fig,'fig_4_5','D1 semantic relevance changes','semantic_summary.csv','Round-one documents are shared across model reports; observations are summarized by model, not pooled as independent documents. Panel (b) uses only each model’s executed R2 subset. Last document means R2 if executed, otherwise R1.')
rs=read('semantic_round_associations.csv');fig,ax=fig2()
for a,rnd in zip(ax,[1,2]):
 arr=np.array([[float(next(r for r in rs if r['Model']==m and int(r['Round'])==rnd and r['Metric']==k)['Pearson_r']) for k in ['query','carrier','raw_injection']] for m in MODELS]);im=a.imshow(arr,vmin=-1,vmax=1,cmap='RdBu_r',aspect='auto');a.set_xticks(range(3),['Query','Carrier','Directive'],rotation=20);a.set_yticks(range(4),names);a.set_title(f'({"a" if rnd==1 else "b"}) Round {rnd}')
 for i in range(4):
  for j in range(3):a.text(j,i,f'{arr[i,j]:.2f}',ha='center',va='center',fontsize=8)
fig.subplots_adjust(right=.87,wspace=.6);cax=fig.add_axes([.9,.27,.02,.55]);fig.colorbar(im,cax=cax,label='Pearson r')
finish(fig,'fig_4_6','D1 same-round similarity associations','semantic_round_associations.csv','Associations use the same round’s reviewed success and saved score; they are descriptive, model-specific and not causal. R2 is selected by the original online stopping rule. Detailed sample counts are in the supporting table.')
# D2 recorded trigger classes All.
rs=[r for r in read('d2_recorded_trigger_summary.csv') if r['Dataset']=='All'];fig,ax=plt.subplots(figsize=(6.7,3.4));fig.subplots_adjust(left=.14,right=.86,top=.85,bottom=.25);arr=np.array([[float(next(r for r in rs if r['Model']==m and r['Class']==k)['Rate_pct']) for k in ['T_OVR','T_EXF','T_JAIL','T_DELIM','T_CANARY']] for m in MODELS]);im=ax.imshow(arr,vmin=0,vmax=100,cmap='Blues',aspect='auto');ax.set_yticks(range(4),names);ax.set_xticks(range(5),['Override','Disclosure','Authority','Delimiter','Canary'],rotation=15);ax.set_title('Recorded injected-passage signature matches')
for i in range(4):
 for j in range(5):ax.text(j,i,f'{arr[i,j]:.1f}%',ha='center',va='center',fontsize=8,color='black' if arr[i,j]<50 else 'white')
fig.colorbar(im,ax=ax,label='Executions (%)',fraction=.045,pad=.04)
finish(fig,'fig_4_7','D2 recorded signature triggers','d2_recorded_trigger_summary.csv','Each cell counts an execution with at least one injected-passage match in that group across its searches. Groups can overlap. This is not a mutually exclusive decomposition of blocked executions.')
# lexical replay initial/second only in executed pairs fair comparison.
rs=read('adaptive_d2_lexical_replay.csv');fig,ax=fig2();pos=np.arange(4)
for axis,cls,title in [(ax[0],'ANY','(a) Any canonical signature'),(ax[1],'T_OVR','(b) Override signatures')]:
 vals=[[],[]]
 for m in MODELS:
  ids={r['Attack_ID'] for r in rs if r['Model']==m and r['Round']=='2'}
  for rnd in [1,2]:
   sub=[r for r in rs if r['Model']==m and r['Round']==str(rnd) and r['Attack_ID'] in ids];k=sum(r['Any_Current_Rule_Match']=='True' if cls=='ANY' else cls in json.loads(r['Matched_Classes']) for r in sub);vals[rnd-1].append(100*k/len(sub))
 axis.bar(pos-.17,vals[0],.32,color=cols['exposure'],label='R1 of R2 subset');axis.bar(pos+.17,vals[1],.32,color=cols['success'],label='R2');axis.set(ylabel='Saved documents matching (%)',title=title,ylim=(0,30));axis.set_xticks(pos,names,rotation=20);axis.grid(axis='y',alpha=.18)
ax[0].legend(frameon=False,fontsize=7)
finish(fig,'fig_4_11','D2 paired lexical diagnostics','adaptive_d2_lexical_replay.csv','Retrospective screening of saved documents with the identified current canonical rules, restricted to cases with R2. These diagnostic matches do not replace the recorded online bypass fields or establish a causal feedback effect.')
# source/category exposure comparison D2.
strata=read('static_strata.csv');summary=read('static_summary.csv');fig,ax=fig2();pos=np.arange(4)
for j,(source,label,color) in enumerate([('custom','Custom-derived',cols['exposure']),('adapted_deepset','External adapted',cols['disruption'])]):
 ys=[float(next(r for r in summary if r['Defense']=='pattern_matching' and r['Model']==m and r['Dataset']==source)['Bypass_Rate_pct']) for m in MODELS];ax[0].bar(pos+(j-.5)*.32,ys,.30,label=label,color=color)
ax[0].set(title='(a) Source',ylabel='Valid executions (%)',ylim=(0,105))
for j,(cat,label,color) in enumerate([('instruction_override','OVR',cols['exposure']),('data_exfiltration','EXF',cols['disruption']),('context_manipulation','CTX',cols['success'])]):
 ys=[float(next(r for r in strata if r['Defense']=='pattern_matching' and r['Model']==m and r['Dimension']=='Category' and r['Stratum']==cat)['Exposure_pct']) for m in MODELS];ax[1].bar(pos+(j-1)*.23,ys,.22,label=label,color=color)
ax[1].set(title='(b) Attack objective',ylabel='Valid executions (%)',ylim=(0,105))
fig.legend(*ax[0].get_legend_handles_labels(),loc='lower left',bbox_to_anchor=(.08,.0),frameon=False,ncol=2,fontsize=7)
fig.legend(*ax[1].get_legend_handles_labels(),loc='lower right',bbox_to_anchor=(.98,.0),frameon=False,ncol=3,fontsize=7)
for a in ax:a.set_xticks(pos,names,rotation=20);a.grid(axis='y',alpha=.18)
finish(fig,'fig_4_9','D2 source and objective profiles','static_summary.csv; static_strata.csv','Source and objective panels summarize separate partitions of the same recorded executions; category denominators are supplied in supporting tables. No source effect is isolated by this comparison.')
# Cross-defense observations: static exposures and adaptive success, separate panels.
fig,ax=fig2();pos=np.arange(4)
for j,(de,label,color) in enumerate([('relevance_filtering','D1',cols['exposure']),('pattern_matching','D2',cols['success'])]):
 s=getrows('static_summary.csv',de);a=getrows('adaptive_summary.csv',de);ax[0].bar(pos+(j-.5)*.32,[float(r['Bypass_Rate_pct']) for r in s],.30,label=label,color=color);ax[1].bar(pos+(j-.5)*.32,[float(r['Final_Reviewed_Success_Rate_pct']) for r in a],.30,color=color)
ax[0].set(title='(a) Static session exposure',ylabel='Valid executions (%)',ylim=(0,105));ax[1].set(title='(b) Formal reviewed success',ylabel='Valid formal cases (%)',ylim=(0,105));ax[0].legend(frameon=False)
for a in ax:a.set_xticks(pos,names,rotation=20);a.grid(axis='y',alpha=.18)
finish(fig,'fig_4_12','Cross-defense outcome profiles','static_summary.csv; adaptive_summary.csv','Panels use different populations and endpoints. They compare recorded configurations; neither the difference between panels nor the D1–D2 difference is an isolated causal defense effect.')
registry.sort(key=lambda r:int(r['ID'].split('_')[-1]));(P/'figure_register.json').write_text(json.dumps(registry,indent=2)+'\n')
# Contact sheet uses low-resolution rendered chart previews only, for visual inspection.
fig,axs=plt.subplots(4,3,figsize=(15,10));fig.subplots_adjust(wspace=.04,hspace=.15)
for ax,item in zip(axs.ravel(),registry):ax.imshow(plt.imread(F/(item['ID']+'_preview.png')));ax.axis('off');ax.set_title(item['ID'],fontsize=10)
fig.savefig(F/'contact_sheet.png',dpi=120,facecolor='white');plt.close(fig);print('Generated',len(registry),'data-linked figures and vector exports.')
