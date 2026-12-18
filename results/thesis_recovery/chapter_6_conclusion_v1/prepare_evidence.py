from pathlib import Path
import csv,json,shutil
from workflow import P,mark
prior=P.parent/'chapter_5_discussion_v1'
shutil.copytree(prior/'data',P/'data',dirs_exist_ok=True)
def rows(n):return list(csv.DictReader((P/'data'/n).open()))
static=[r for r in rows('static_summary.csv') if r['Dataset']=='All'];adaptive=[r for r in rows('adaptive_summary.csv') if r['Dataset']=='All']
assert sum(int(r['Valid_Executions']) for r in static)==2354
assert sum(int(r['Valid_Cases']) for r in adaptive)==798
assert sum(int(r['Additional_Successes_After_R1'])>0 for r in adaptive)==7
source=list(csv.DictReader((prior/'empirical_claim_register.csv').open()))
loc={'E01':'6.1.1; 6.2.1','E02':'6.1.2','E03':'6.1.2; 6.2.1','E04':'6.1.3','E05':'6.1.3; 6.2.2','E06':'6.1.3','E07':'6.1.4','E08':'6.1.5','E09':'6.1.4; 6.2.1','E10':'6.1.5','E11':'6.1.5','E12':'6.1.6','E13':'6.1.6','E14':'6.1.7','E15':'6.1.7','E16':'6.2.2'}
with (P/'conclusion_claim_register.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=['ID','Conclusion_Sections','Topic','Verified_Anchor','Saved_Data','Earlier_Results_Method_Location','Interpretation_Boundary']);w.writeheader()
    for r in source:w.writerow({'ID':r['ID'],'Conclusion_Sections':loc[r['ID']],'Topic':r['Topic'],'Verified_Anchor':r['Verified_Anchor'],'Saved_Data':r['Saved_Data'],'Earlier_Results_Method_Location':r['Results_Method_Location'],'Interpretation_Boundary':r['Interpretation_Boundary']})
questions=json.loads((P/'inputs/research_questions.json').read_text())
with (P/'conclusion_rq_map.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=['RQ','Question','Conclusion','Results','Discussion']);w.writeheader()
    for n,r in enumerate(questions,2):w.writerow({'RQ':r['RQ'],'Question':r['Question'],'Conclusion':f'6.1.{n}','Results':r['Results'],'Discussion':{'RQ1':'5.2','RQ2':'5.3','RQ3':'5.4.1–5.4.2','RQ4':'5.4.3–5.4.4','RQ5':'5.5','RQ6':'5.6'}[r['RQ']]})
future=[
{'ID':'F1','Section':'6.3.1','Priority':'Establish matched comparisons','Proposed_Action':'Use common tasks and recorded configurations; equalize attempts when separating response feedback from another submission opportunity.','Evidence_Added':'Defense-only comparisons and a defined feedback-versus-attempt contrast.','Current_Status':'Future proposal; not an executed experiment.'},
{'ID':'F2','Section':'6.3.2','Priority':'Extend the retrieval threat model','Proposed_Action':'Introduce controlled corpus poisoning and record whether the passage is retrieved, admitted and followed.','Evidence_Added':'Natural retrieval participation before the already studied handling boundary.','Current_Status':'Future proposal; no natural-retrieval rate claimed.'},
{'ID':'F3','Section':'6.3.3','Priority':'Validate operating points and task utility','Proposed_Action':'Separate calibration/validation queries; examine domain and quotation stress cases; assess answer quality and task completion.','Evidence_Added':'Transfer of the threshold and the relationship between retained context and useful authorized output.','Current_Status':'Future proposal; existing benign results concern content availability/retention.'},
{'ID':'F4','Section':'6.3.4','Priority':'Evaluate broader defense mechanisms','Proposed_Action':'Compare additional filter/non-filter mechanisms and concrete ordered combinations using mechanism-specific records.','Evidence_Added':'Individual/joint handling, security, utility and interaction evidence.','Current_Status':'Future proposal; no unexecuted defense result or combined efficacy claimed.'},
{'ID':'F5','Section':'6.3.5','Priority':'Broaden adaptive and behavioral coverage','Proposed_Action':'Vary bounded budgets, source/objective strata, document forms, tools and memory conditions, with matched clean controls where needed.','Evidence_Added':'Coverage and behavioral transfer beyond the selected two-round setting.','Current_Status':'Future proposal; no predicted outcome reported as established.'},
{'ID':'F6','Section':'6.3.6','Priority':'Strengthen execution reconstruction and cost evidence','Proposed_Action':'Record model/provider artifacts and effective serving metadata; measure component timing under documented hardware/load.','Evidence_Added':'More complete serving reconstruction and traceable resource/latency comparisons.','Current_Status':'Future proposal; no current filter-only speedup asserted.'}
]
(P/'future_work_register.json').write_text(json.dumps(future,ensure_ascii=False,indent=2)+'\n')
requirements='# Chapter 6 university guidance map\n\nSource: preserved user-supplied thesis_format.md. The available guidance requires the following final-chapter content.\n\n| Requirement | Chapter location |\n|---|---|\n| Main conclusions | §6.1, including the central answer and six question-specific conclusions |\n| Importance and relevance to the field | §6.2 and Table 6.1 |\n| Proposed future improvements | §6.3 and Table 6.2 |\n| Concluding synthesis | §6.4 |\n| APA references | Checked source-linked author–date citations and a separate subset of the active unnumbered master reference list |\n\nFinal formatting and the under-200-word abstract remain whole-thesis work after the main text. No extra university requirements are inferred.\n'
(P/'UNIVERSITY_REQUIREMENTS_MAP.md').write_text(requirements)
mark('C6-01','Preserved Chapters 1–5, active references, question map, guidance, handoff and living records; mapped the required final-chapter content.',['inputs/','UNIVERSITY_REQUIREMENTS_MAP.md'])
mark('C6-02','Reconciled the settled population/progression anchors and mapped 16 checked evidence entries and all six unchanged questions to the conclusions.',['data/','conclusion_claim_register.csv','conclusion_rq_map.csv','future_work_register.json'])
print('Prepared 16 conclusion anchors, six RQ mappings and six prospective extension records.')
