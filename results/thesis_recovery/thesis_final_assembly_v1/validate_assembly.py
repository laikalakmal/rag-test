"""Validate the assembled thesis independently of the authoring pipeline."""
from pathlib import Path
import csv,hashlib,json,re,sys,zipfile
from pypdf import PdfReader
from workflow import P,V
def sha(f):
    h=hashlib.sha256()
    with Path(f).open('rb') as stream:
        for block in iter(lambda:stream.read(1048576),b''):h.update(block)
    return h.hexdigest()
checks=[]
def check(name,ok,detail):checks.append({'check':name,'pass':bool(ok),'detail':detail})
inputs=json.loads((P/'input_snapshot_hashes.json').read_text());bad=[n for n,h in inputs.items() if sha(P/'inputs'/n)!=h]
check('Preserved phase-start snapshots',not bad,{'checked':len(inputs),'mismatches':bad})
annex=Path('/home/laika/Downloads/research docs/Annex_04_Final_THESIS_Format.docx')
check('Supplied Annex matches preserved authority',sha(annex)==sha(P/'inputs'/annex.name),str(annex))
sources=json.loads((P/'source_manifest.json').read_text());bad=[n for n,h in sources.items() if not Path(n).exists() or sha(n)!=h]
check('Empirical source preservation',not bad,{'protected_sources':len(sources),'missing_or_changed':bad})
extra=json.loads((P/'additional_source_hashes.json').read_text())
check('Implementation specification source unchanged',all(sha(n)==h for n,h in extra.items()),extra)
for f in (P/'inputs').glob('*.md'):
    if not f.name.startswith(('CHAPTER_','APPENDIX_')):continue
    before=[line for line in f.read_text().splitlines() if line.startswith('|')];after=[line for line in (P/'reviewed'/f.name).read_text().splitlines() if line.startswith('|')]
    check('Numerical table preservation: '+f.name,before==after,{'table_lines_before':len(before),'table_lines_after':len(after)})
rq=(P/'inputs/RESEARCH_QUESTION_EVIDENCE_MAP.csv').read_bytes()
check('Approved RQ map unchanged',rq==(V/'RESEARCH_QUESTION_EVIDENCE_MAP.csv').read_bytes(),'D22 wording preserved.')
check('Chapter 1 questions unchanged',(P/'reviewed/CHAPTER_1_INTRODUCTION.md').read_bytes()==(P/'inputs/CHAPTER_1_INTRODUCTION.md').read_bytes(),'Introduction/aim/objectives/RQs remain unchanged.')
registry=json.loads((P/'inputs/verified_sources.json').read_text());bib=(P/'latex/references.bib').read_text();bbl=(P/'latex/build/main.bbl').read_text()
bibkeys=set(re.findall(r'^@\w+\{([^,]+),',bib,re.M));used=set(re.findall(r'\\entry\{([^}]+)\}',bbl))
check('APA reference coverage',bibkeys==set(registry) and used==set(registry),{'registered':len(registry),'bib_entries':len(bibkeys),'used_entries':len(used),'missing':sorted(set(registry)-used)})
log=(P/'latex/build/main.log').read_text(errors='replace');blg=(P/'latex/build/main.blg').read_text(errors='replace')
badlog=re.findall(r'^.*(?:Overfull \\[hv]box|Missing character:|undefined|multiply defined|Float too large|^! ).*$',log,re.M)
check('Compilation has no unresolved content/layout diagnostics',not badlog and 'ERROR' not in blg,{'diagnostics':badlog,'note':'The installed longtable emits a known upstream informational glue message; it is not an unresolved layout or reference error.'})
figs=json.loads((P/'figure_source_checks.json').read_text());bad=[]
for f in figs:
    asset=P/'latex'/f['Embedded_Asset'];original=Path(f['Original'])
    if sha(asset)!=sha(original) or sha(asset)!=f['SHA256']:bad.append(f['Figure'])
check('All embedded figures independently match intended sources',len(figs)==21 and not bad,{'figures':len(figs),'mismatches':bad})
elements=json.loads((P/'latex_element_inventory.json').read_text());lots=(P/'latex/build/main.lot').read_text();lofs=(P/'latex/build/main.lof').read_text()
check('Figure/table navigation complete',len(re.findall(r'\\contentsline \{figure\}',lofs))==21 and len(re.findall(r'\\contentsline \{table\}',lots))==52,{'expected_figures':21,'expected_tables':52})
spec=json.loads((P/'canonical_d2_specification.json').read_text());patterns=sum(len(v['patterns']) for v in spec['Groups'].values())
check('Full D2 implementation appendix',patterns==25 and len(spec['Lookalike_Map'])==27 and (P/'latex/chapters/appendix_C.tex').exists(),{'canonical_expressions':patterns,'lookalike_mappings':len(spec['Lookalike_Map'])})
abstract=(P/'ABSTRACT.md').read_text().split('\n\n',1)[1].strip();check('Abstract meets supplied limit',len(abstract.split())<200,{'words':len(abstract.split()),'limit':'fewer than200words'})
pdf=P/'latex/build/main.pdf';r=PdfReader(pdf);text=(P/'pdf_text.txt').read_text();cover=r.pages[0].extract_text()
meta=json.loads((P/'metadata.json').read_text())
check('Confirmed front-matter metadata',all(s in cover for s in [meta['student'],meta['registration'],meta['supervisor'],meta['submission']]),meta)
check('No raw citation or drafting markers',not re.search(r'\[@[A-Za-z]|@cite\{|ASSEMBLY_IMAGE_PATH|\bTODO\b|\bTBD\b|\[Your Full Name\]|\[Supervisor Name\]|whole.thesis\s*assembly',text),'No raw markers, resolved assembly instructions or unfilled identity placeholders. Signature/date lines are intentionally unsigned.')
for n in range(1,7):
    check(f'Main chapter {n} present',bool(re.search(r'Chapter\s+'+str(n)+r'\b',text)), 'Numbered main chapter retained.')
check('References and all three appendices present','References' in text and all(re.search(r'Appendix\s*'+letter+r'\b',text) for letter in 'ABC'),'Unnumbered APA reference section and lettered appendices; PDF extraction may omit interword spaces.')
review=json.loads((P/'render_review.json').read_text())
check('Current PDF rendered and geometry checked',review['PDF_SHA256']==sha(pdf) and not review['Boundary_Flags'],{'pages':len(r.pages),'boundary_flags':len(review['Boundary_Flags'])})
if review.get('Layout_Review_Status')=='complete':check('Visual review recorded',bool(review.get('Visual_Review')),'Full-document overview plus full-size checks of cover/navigation, equations, figures, tables and dense appendix pages.')
if (P/'final_artifact_hashes.json').exists():
    artifacts=json.loads((P/'final_artifact_hashes.json').read_text());bad=[n for n,h in artifacts.items() if not Path(n).exists() or sha(n)!=h]
    check('Delivered artifact hashes',not bad,{'files':len(artifacts),'mismatches':bad})
if (P/'portable_build_validation.json').exists():
    portable=json.loads((P/'portable_build_validation.json').read_text())
    check('Actual source ZIP builds independently',portable['status']=='pass' and portable['text_identical_to_delivered_build'],portable)
report={'status':'pass' if all(x['pass'] for x in checks) else 'fail','date':'2026-11-15','pages':len(r.pages),'abstract_words':len(abstract.split()),'references':len(used),'figures':21,'tables':52,'appendices':3,'checks':checks}
(P/'validation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':report['status'],'checks':len(checks),'pages':len(r.pages),'failed':[x for x in checks if not x['pass']]},ensure_ascii=False))
if report['status']!='pass':sys.exit(1)
