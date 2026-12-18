from pathlib import Path
import re,json,csv,difflib,hashlib
from workflow import P,mark
files=sorted((P/'reviewed').glob('*.md'))
items=[];tables=[];figs=[];headers=[]
for f in files:
    s=f.read_text();section=''
    for block in s.split('\n\n'):
        if block.startswith('#'):section=block.splitlines()[0];headers.append({'File':f.name,'Heading':section})
        if len(block.split())>=45 and not block.startswith(('|','#','!','*Table','*Figure')):
            clean=re.sub(r'https?://\S+','',block).lower();clean=re.sub(r'[^a-z0-9 ]',' ',clean);items.append((f.name,section,block,clean))
    for m in re.finditer(r'!\[([^\]]*)\]\(([^)]+)\)',s):
        path=Path(m.group(2));figs.append({'File':f.name,'Alt':m.group(1),'Path':str(path),'Exists':path.exists(),'Vector_Exists':path.with_suffix('.pdf').exists()})
    lines=s.splitlines()
    for i,line in enumerate(lines):
        if line.startswith('|') and (i==0 or not lines[i-1].startswith('|')):
            j=i
            while j<len(lines) and lines[j].startswith('|'):j+=1
            tables.append({'File':f.name,'Line':i+1,'Columns':len(line.strip('|').split('|')),'Rows':j-i})
similar=[]
for i,a in enumerate(items):
    for b in items[i+1:]:
        if a[0]!=b[0] or a[1]!=b[1]:continue
        common=set(a[3].split())&set(b[3].split());union=set(a[3].split())|set(b[3].split());score=len(common)/len(union)
        if score>=.36:similar.append({'File':a[0],'Section':a[1],'Jaccard':round(score,3),'A':a[2],'B':b[2]})
(P/'paragraph_review_candidates.json').write_text(json.dumps(sorted(similar,key=lambda r:-r['Jaccard']),ensure_ascii=False,indent=2)+'\n')
(P/'figure_inventory.json').write_text(json.dumps(figs,indent=2)+'\n');(P/'table_inventory.json').write_text(json.dumps(tables,indent=2)+'\n');(P/'heading_inventory.json').write_text(json.dumps(headers,ensure_ascii=False,indent=2)+'\n')
mark('FA-01','Preserved all six chapters, appendices, active references, source hashes, supplied Annex and proposal/interim metadata.',['inputs/','input_snapshot_hashes.json'])
mark('FA-02','Verified proposal name/registration/supervisor and user-confirmed November2026; read and visually inspected Annex04 cover and structure; distinguished explicit requirements from Word defaults.',['metadata.json','inputs/Annex_04_Final_THESIS_Format.docx'])
print(json.dumps({'paragraphs':len(items),'same_section_review_candidates':len(similar),'figures':len(figs),'missing_figures':sum(not x['Exists'] for x in figs),'tables':len(tables),'wide_tables':[x for x in tables if x['Columns']>=9]},indent=2))
for r in sorted(similar,key=lambda r:-r['Jaccard'])[:18]:print(r['File'],r['Section'],r['Jaccard'],'\nA:',r['A'][:250],'\nB:',r['B'][:250])
