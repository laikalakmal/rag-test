from pathlib import Path
import json,shutil,re
P=Path(__file__).resolve().parent;ROOT=Path('/data/learn-ai/rag-test');V=Path('/data/my-vault/Research/thesis');DEST=V/'artifacts/thesis_recovery'/P.name
def sync():shutil.copytree(P,DEST,dirs_exist_ok=True,ignore=shutil.ignore_patterns('__pycache__'))
def mark(task,note,outputs):
    path=P/'progress.json';d=json.loads(path.read_text());d[task]={'status':'complete','note':note,'outputs':outputs};path.write_text(json.dumps(d,indent=2)+'\n')
    plan=(P/'CHAPTER_1_2_COMPLETION_PLAN.md').read_text()
    for t in d:plan=plan.replace(f'- [ ] **{t}',f'- [x] **{t}')
    (P/'CHAPTER_1_2_COMPLETION_PLAN.md').write_text(plan);shutil.copy2(P/'CHAPTER_1_2_COMPLETION_PLAN.md',V/'CHAPTER_1_2_COMPLETION_PLAN.md')
    md='# Chapters 1–2 completion tasks\n\n| Task | Status | Output / finding |\n|---|---|---|\n'
    for n in range(1,13):
        key=f'C12-{n:02}';r=d.get(key,{});md+=f"| {key} | {'Complete' if r else 'Pending'} | {r.get('note',r.get('output',''))} |\n"
    (P/'CHAPTER_1_2_COMPLETION_TASKS.md').write_text(md);shutil.copy2(P/'CHAPTER_1_2_COMPLETION_TASKS.md',V/'CHAPTER_1_2_COMPLETION_TASKS.md')
    master=(V/'Thesis_Master_Plan.md').read_text();master=re.sub(r'\*\*Chapters 1–2 completion in progress:\*\*[^\n]*',f'**Chapters 1–2 completion in progress:** {len(d)}/12 tasks implemented; latest {task}. See [the task list](CHAPTER_1_2_COMPLETION_TASKS.md) and versioned `chapter_1_2_completion_v1/` package.',master);(V/'Thesis_Master_Plan.md').write_text(master);sync()
