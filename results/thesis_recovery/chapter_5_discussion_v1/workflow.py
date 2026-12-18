from pathlib import Path
import json,shutil
P=Path(__file__).resolve().parent
V=Path('/data/my-vault/Research/thesis')
DEST=V/'artifacts/thesis_recovery'/P.name
def sync():shutil.copytree(P,DEST,dirs_exist_ok=True,ignore=shutil.ignore_patterns('__pycache__'))
def mark(task,note,outputs):
    f=P/'progress.json'; d=json.loads(f.read_text());d[task]={'status':'complete','note':note,'outputs':outputs};f.write_text(json.dumps(d,indent=2)+'\n')
    plan=(P/'CHAPTER_5_DISCUSSION_PLAN.md').read_text()
    for key in d:plan=plan.replace(f'- [ ] **{key}',f'- [x] **{key}')
    (P/'CHAPTER_5_DISCUSSION_PLAN.md').write_text(plan);shutil.copy2(P/'CHAPTER_5_DISCUSSION_PLAN.md',V/'CHAPTER_5_DISCUSSION_PLAN.md')
    tasks='# Chapter 5 Discussion: task record\n\n| Task | Status | Completed work |\n|---|---|---|\n'
    for n in range(1,11):
        key=f'C5-{n:02}';r=d.get(key,{});tasks+=f"| {key} | {'Complete' if r else 'Pending'} | {r.get('note','')} |\n"
    (P/'CHAPTER_5_DISCUSSION_TASKS.md').write_text(tasks);shutil.copy2(P/'CHAPTER_5_DISCUSSION_TASKS.md',V/'CHAPTER_5_DISCUSSION_TASKS.md');sync()
