from pathlib import Path
import json,shutil
P=Path(__file__).resolve().parent
V=Path('/data/my-vault/Research/thesis')
DEST=V/'artifacts/thesis_recovery'/P.name
def sync():shutil.copytree(P,DEST,dirs_exist_ok=True,ignore=shutil.ignore_patterns('__pycache__','render','build'))
def mark(key,note,outputs):
    f=P/'progress.json';d=json.loads(f.read_text());d[key]={'status':'complete','note':note,'outputs':outputs};f.write_text(json.dumps(d,indent=2)+'\n')
    plan=(P/'FINAL_ASSEMBLY_PLAN.md').read_text()
    for task in d:plan=plan.replace(f'- [ ] **{task}',f'- [x] **{task}')
    (P/'FINAL_ASSEMBLY_PLAN.md').write_text(plan);shutil.copy2(P/'FINAL_ASSEMBLY_PLAN.md',V/'FINAL_ASSEMBLY_PLAN.md')
    tasks='# Final assembly task record\n\n| Task | Status | Completed work |\n|---|---|---|\n'
    for i in range(1,14):
        task=f'FA-{i:02}';r=d.get(task,{});tasks+=f"| {task} | {'Complete' if r else 'Pending'} | {r.get('note','')} |\n"
    (P/'FINAL_ASSEMBLY_TASKS.md').write_text(tasks);shutil.copy2(P/'FINAL_ASSEMBLY_TASKS.md',V/'FINAL_ASSEMBLY_TASKS.md');sync()
