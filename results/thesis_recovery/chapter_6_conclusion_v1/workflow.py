from pathlib import Path
import json,shutil
P=Path(__file__).resolve().parent
V=Path('/data/my-vault/Research/thesis')
DEST=V/'artifacts/thesis_recovery'/P.name
NAME='CHAPTER_6_CONCLUSION_AND_FUTURE_WORK.md'
def sync():shutil.copytree(P,DEST,dirs_exist_ok=True,ignore=shutil.ignore_patterns('__pycache__'))
def mark(key,note,outputs):
    f=P/'progress.json';d=json.loads(f.read_text());d[key]={'status':'complete','note':note,'outputs':outputs};f.write_text(json.dumps(d,indent=2)+'\n')
    plan=(P/'CHAPTER_6_COMPLETION_PLAN.md').read_text()
    for task in d:plan=plan.replace(f'- [ ] **{task}',f'- [x] **{task}')
    (P/'CHAPTER_6_COMPLETION_PLAN.md').write_text(plan);shutil.copy2(P/'CHAPTER_6_COMPLETION_PLAN.md',V/'CHAPTER_6_COMPLETION_PLAN.md')
    tasks='# Chapter 6 completion tasks\n\n| Task | Status | Completed work |\n|---|---|---|\n'
    for n in range(1,9):
        task=f'C6-{n:02}';row=d.get(task,{});tasks+=f"| {task} | {'Complete' if row else 'Pending'} | {row.get('note','')} |\n"
    (P/'CHAPTER_6_COMPLETION_TASKS.md').write_text(tasks);shutil.copy2(P/'CHAPTER_6_COMPLETION_TASKS.md',V/'CHAPTER_6_COMPLETION_TASKS.md');sync()
