"""Maintain this offline revision's snapshots, checklist and completion journal."""
from pathlib import Path
import csv,hashlib,json,re,shutil,sys
P=Path(__file__).resolve().parent
ROOT=Path('/data/learn-ai/rag-test')
V=Path('/data/my-vault/Research/thesis')
DEST=V/'artifacts/thesis_recovery'/P.name
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def initialize():
    (P/'inputs').mkdir(parents=True,exist_ok=True)
    (P/'data').mkdir(exist_ok=True);(P/'figures').mkdir(exist_ok=True)
    names=['CHAPTER_3_METHODOLOGY.md','CHAPTER_4_RESULTS.md','APPENDIX_CHAPTER_3_REPRODUCIBILITY.md','APPENDIX_CHAPTER_4_RESULTS.md','Thesis_Master_Plan.md','CHAPTER_3_4_ENRICHMENT_PLAN.md','CHAPTER_3_4_ENRICHMENT_TASKS.md','CONSOLIDATED_RESEARCH_DECISIONS.md','Thesis_Content_Analysis.md']
    for n in names:
        if not (P/'inputs'/n).exists():shutil.copy2(V/n,P/'inputs'/n)
    if not (P/'input_snapshot_hashes.json').exists():
        (P/'input_snapshot_hashes.json').write_text(json.dumps({str(V/n):sha(P/'inputs'/n) for n in names},indent=2)+'\n')
    master=(V/'Thesis_Master_Plan.md').read_text()
    if '**Plan version:** 1.26' in master:
        master=master.replace('**Plan version:** 1.26','**Plan version:** 1.27')
        master=master.replace('## 7. Current next action\n','## 7. Current next action\n\n**Enrichment execution:** started; EN-01 in progress. Package: `artifacts/thesis_recovery/chapter_3_4_enrichment_v1/`. User authorized sequential completion on 15 November 2026.\n')
        master+='\n- v1.27 (2026-11-15): Began user-authorized EN-01–20 execution; preserved pre-revision chapters, appendices and planning records. Progress is recorded in the execution package and checklist. No evaluations rerun.\n'
        (V/'Thesis_Master_Plan.md').write_text(master)
def mark(task,note,outputs):
    path=V/'CHAPTER_3_4_ENRICHMENT_TASKS.md';text=path.read_text()
    text=text.replace(f'- [ ] **{task}',f'- [x] **{task}')
    text=text.replace('Planning is complete. All execution tasks below remain **Not started**. Reading the current chapters to construct the plan does not count as the requested deep evidence investigation or revision.','Execution is in progress. Checked tasks are implemented and verified; user content review remains separate. See the completion record below for evidence.')
    text=text.replace('**Version:** 1.1.','**Version:** 1.2.')
    text=text.replace('| EN-01–20 execution | Not started | First execution task is EN-01. |','| EN-01–20 execution | In progress | Sequential work is recorded below; completed outputs are retained in the versioned execution package. |')
    text=text.replace('| Planning deliverable | Complete; ready for review | Chapter text unchanged. |','| Planning deliverable | Accepted for execution | User authorized sequential completion on 15 November 2026. |')
    if '## Completion record' not in text:text+='\n## Completion record\n\n| Task | Implemented output and finding |\n|---|---|\n'
    row=f'| {task} | {note} Outputs: '+', '.join(outputs)+' |\n'
    if re.search(r'^\| '+re.escape(task)+r' \|',text,re.M):text=re.sub(r'^\| '+re.escape(task)+r' \|.*\n',lambda m:row,text,flags=re.M)
    else:text+=row
    path.write_text(text)
    journal=P/'progress.json';records=json.loads(journal.read_text()) if journal.exists() else {}
    records[task]={'status':'implemented','note':note,'outputs':outputs}
    journal.write_text(json.dumps(records,indent=2)+'\n')
    master=(V/'Thesis_Master_Plan.md').read_text()
    master=re.sub(r'\*\*Enrichment execution:\*\*[^\n]*',f'**Enrichment execution:** {len(records)}/20 tasks implemented; latest {task}. Package: `artifacts/thesis_recovery/chapter_3_4_enrichment_v1/`. See the live checklist for outputs and current task status.',master)
    (V/'Thesis_Master_Plan.md').write_text(master)
    shutil.copy2(path,P/'CHAPTER_3_4_ENRICHMENT_TASKS.md')
    sync()
def sync():
    shutil.copytree(P,DEST,dirs_exist_ok=True,ignore=shutil.ignore_patterns('__pycache__'))
if __name__=='__main__':
    initialize()
    if len(sys.argv)>1:mark(sys.argv[1],sys.argv[2],sys.argv[3:])
    else:sync()
