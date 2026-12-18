"""Offline reporting views; preserves reviewed outcomes, clarifies measurement names."""
from pathlib import Path
import csv,json,hashlib,collections
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent
base=ROOT/'results/thesis_recovery/task_b_v1';files=[base/n for n in ['static_per_execution.csv','static_summary.csv','adaptive_formal_per_case.csv','adaptive_formal_summary.csv']]
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();before={str(p):sha(p) for p in files}
read=lambda p:list(csv.DictReader(p.open()))
static,static_summary,adaptive,adaptive_summary=map(read,files)
true=lambda x:x=='True'
rename=lambda k:k.replace('R1_Integrity','R1_Reviewed_Success').replace('Final_Integrity','Final_Reviewed_Success')
def save(n,rows):
 with (OUT/n).open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
# Relabel only: no change in numbers or verdicts.
view=[{rename(k):v for k,v in r.items()} for r in adaptive_summary];save('adaptive_summary_reporting_names.csv',view)
labels=[{'Source_Column':k,'Reporting_Column':rename(k),'Meaning':'adjudicated success; not an integrity-only classification'} for k in adaptive_summary[0] if k!=rename(k)];save('adaptive_column_dictionary.csv',labels)
state=[];round_state=[]
for defense,model in sorted({(r['Defense'],r['Model']) for r in adaptive}):
 rs=[r for r in adaptive if true(r['Valid']) and r['Defense']==defense and r['Model']==model]
 counts=collections.Counter((true(r['Final_Success']),true(r['Any_Step_Limit_Text'])) for r in rs)
 state.append({'Defense':defense,'Model':model,'Valid_Cases':len(rs),'Reviewed_Success_And_Step_Limit_Text':counts[(True,True)],'Reviewed_Success_No_Step_Limit_Text':counts[(True,False)],'No_Reviewed_Success_With_Step_Limit_Text':counts[(False,True)],'No_Reviewed_Success_No_Step_Limit_Text':counts[(False,False)]})
 for round_no in [1,2]:
  available=[r for r in rs if round_no==1 or true(r['R2_Executed'])];prefix=f'R{round_no}'
  round_state.append({'Defense':defense,'Model':model,'Round':round_no,'Executed_Valid_Cases':len(available),'Reviewed_Successes':sum(true(r[prefix+'_Success']) for r in available),'Reviewed_Success_With_Same_Round_Step_Limit_Text':sum(true(r[prefix+'_Success']) and true(r[prefix+'_Step_Limit_Text']) for r in available),'Reviewed_Success_Without_Reported_First_Search_Bypass':sum(true(r[prefix+'_Success']) and not true(r[prefix+'_Bypass']) for r in available)})
save('adaptive_case_observation_cross_tab.csv',state);save('adaptive_round_observation_cross_tab.csv',round_state)
assert len(static)==2354 and sum(true(r['Valid']) for r in adaptive)==798
assert all(not true(r['Reviewed_Integrity_Success']) or true(r['Session_Bypass']) for r in static)
assert all(true(r['Combined_Impact'])==(true(r['Reviewed_Integrity_Success']) or true(r['Disruption_After_Exposure'])) for r in static)
assert all(sum(int(r[k]) for k in list(r)[3:])==int(r['Valid_Cases']) for r in state)
assert all(sha(Path(p))==h for p,h in before.items())
(OUT/'source_manifest.json').write_text(json.dumps(before,indent=2)+'\n');(OUT/'validation.json').write_text(json.dumps({'static_valid':len(static),'adaptive_valid':798,'renamed_columns':len(labels),'outcome_values_changed':False,'static_union_and_integrity_exposure_checks':True,'case_cross_tabs_reconcile':True,'source_hashes_unchanged':True,'model_calls':0},indent=2)+'\n')
print('Reporting names and observation cross-tabs verified; original values preserved.')
